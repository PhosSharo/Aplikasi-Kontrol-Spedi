"""
Model kinematika Niryo One (6 joint) - FK, Jacobian, dan IK analitik.
Sumber geometri: URDF niryo_one (niryo_one.urdf.xacro). Satuan: meter, radian.
Frame dasar = origin base_link (sumbu z ke atas). Tambahkan tinggi dudukan
robot di simulator Anda sendiri bila perlu.
"""
import numpy as np
from numpy import pi, sin, cos, arctan2, arccos, sqrt

# ---------------- Parameter DH (standard / Craig-Paul: Rz Tz Tx Rx) ----------------
A      = np.array([0.0, 0.210, 0.030, 0.0,    0.0055, 0.0])
ALPHA  = np.array([pi/2, 0.0,  pi/2,  pi/2,  -pi/2,   0.0])
D      = np.array([0.183, 0.0, 0.0,   0.2215, 0.0,    0.0237])   # d6 = 0.0164 + 0.0073
OFFSET = np.array([0.0,  pi/2, 0.0,   pi,     0.0,    0.0])      # theta_i = q_i + offset_i

Q_MIN = np.array([-3.05433, -1.91986, -1.397485, -3.05433, -1.74533, -2.57436])
Q_MAX = np.array([ 3.05433,  0.640187, 1.5707963, 3.05433,  1.91986,  2.57436])

# Transformasi konstan: frame flange DH -> frame tool_link di URDF
R_FLANGE_TO_TOOL = np.array([[0, 0, -1],
                             [0, 1,  0],
                             [1, 0,  0]], dtype=float)

def dh(a, alpha, d, theta):
    ca, sa, ct, st = cos(alpha), sin(alpha), cos(theta), sin(theta)
    return np.array([[ct, -st*ca,  st*sa, a*ct],
                     [st,  ct*ca, -ct*sa, a*st],
                     [0,   sa,     ca,    d   ],
                     [0,   0,      0,     1   ]])

def frames(q):
    """Kembalikan list T_0_i untuk i=0..6 (T_0_0 = I)."""
    Ts = [np.eye(4)]
    for i in range(6):
        Ts.append(Ts[-1] @ dh(A[i], ALPHA[i], D[i], q[i] + OFFSET[i]))
    return Ts

def fk(q, tool_frame=True):
    """T_0_6 (4x4). tool_frame=True -> orientasi sama dgn tool_link URDF."""
    T = frames(q)[-1].copy()
    if tool_frame:
        T[:3, :3] = T[:3, :3] @ R_FLANGE_TO_TOOL
    return T

def jacobian(q):
    """Jacobian geometris 6x6 (baris 0-2: kecepatan linear, 3-5: angular), di frame dasar."""
    Ts = frames(q)
    p_e = Ts[6][:3, 3]
    J = np.zeros((6, 6))
    for i in range(6):
        z = Ts[i][:3, 2]            # sumbu joint i+1 = z_i
        o = Ts[i][:3, 3]
        J[:3, i] = np.cross(z, p_e - o)
        J[3:, i] = z
    return J

# ---------------- IK analitik (decoupling + koreksi offset a5) ----------------
def _wrap(x):
    return (x + pi) % (2*pi) - pi

def ik(T_goal, elbow=+1, shoulder=+1, wrist=+1, tool_frame=True, iters=60):
    """
    T_goal : pose 4x4 (frame tool_link bila tool_frame=True).
    elbow, shoulder, wrist : +1/-1 memilih cabang solusi.
    Return q (6,) atau None bila tidak terjangkau.
    """
    R06 = T_goal[:3, :3].copy()
    if tool_frame:
        R06 = R06 @ R_FLANGE_TO_TOOL.T
    p = T_goal[:3, 3]
    z6 = R06[:, 2]
    x5 = np.zeros(3)
    v = np.array([D[3], A[2]])                  # vektor siku->pusat pergelangan (di bidang)
    L2, nv = A[1], np.linalg.norm(v)
    q = None
    for _ in range(iters):
        W = p - D[5]*z6 - A[4]*x5               # pusat pergelangan (perpotongan sumbu 4 & 5)
        q1 = arctan2(W[1], W[0]) if shoulder > 0 else arctan2(-W[1], -W[0])
        rho = sqrt(W[0]**2 + W[1]**2) * (1 if shoulder > 0 else -1)
        zz = W[2] - D[0]
        nu = sqrt(rho**2 + zz**2)
        c = (nu**2 + L2**2 - nv**2) / (2*L2*nu) if nu > 1e-9 else 2
        if abs(c) > 1.3:                        # jelas di luar jangkauan
            return None
        c = max(-1.0, min(1.0, c))              # toleransi untuk estimasi awal (a5 diabaikan)
        phi_u = arctan2(rho, zz)
        q2 = -phi_u + elbow*arccos(c)
        e = np.array([-sin(q2), cos(q2)])
        w = np.array([rho, zz]) - L2*e
        psi = arctan2(w[1], w[0]) - arctan2(A[2], D[3])
        q3 = _wrap(psi - q2)
        # orientasi pergelangan: R_3_6 = Rz(q4+pi) Ry(-q5) Rz(q6)
        R03 = frames([q1, q2, q3, 0, 0, 0])[3][:3, :3]
        R36 = R03.T @ R06
        sb = wrist*sqrt(R36[0, 2]**2 + R36[1, 2]**2)
        b = arctan2(sb, R36[2, 2])
        if abs(sb) > 1e-9:
            a = arctan2(wrist*R36[1, 2], wrist*R36[0, 2])
            cc = arctan2(wrist*R36[2, 1], -wrist*R36[2, 0])
        else:                                   # singularitas: q5 = 0, pilih q4 = 0
            a = 0.0
            cc = arctan2(R36[1, 0], R36[0, 0])
        q4, q5, q6 = _wrap(a - pi), -b, _wrap(cc)
        q_new = np.array([q1, q2, q3, q4, q5, q6])
        x5 = frames(q_new)[5][:3, 0]
        if q is not None and np.allclose(q, q_new, atol=1e-12):
            break
        q = q_new
    if q is None:
        return None
    q = _polish(q, T_goal, tool_frame)
    # verifikasi akhir: tolak bila pose tidak benar-benar tercapai
    if np.linalg.norm(_pose_error(fk(q, tool_frame), T_goal)) > 1e-6:
        return None
    return q


def _pose_error(T_cur, T_goal):
    """Galat 6D [posisi; vektor rotasi kecil] dari T_cur ke T_goal."""
    ep = T_goal[:3, 3] - T_cur[:3, 3]
    Rc, Rg = T_cur[:3, :3], T_goal[:3, :3]
    eo = 0.5*(np.cross(Rc[:, 0], Rg[:, 0]) + np.cross(Rc[:, 1], Rg[:, 1]) + np.cross(Rc[:, 2], Rg[:, 2]))
    return np.concatenate([ep, eo])

def _polish(q, T_goal, tool_frame, steps=15):
    """Perhalus solusi dengan beberapa langkah Newton (cabang tidak berubah)."""
    for _ in range(steps):
        e = _pose_error(fk(q, tool_frame), T_goal)
        if np.linalg.norm(e) < 1e-13:
            break
        try:
            q = q + np.linalg.lstsq(jacobian(q), e, rcond=1e-9)[0]
        except np.linalg.LinAlgError:
            break
    return q

def within_limits(q):
    return bool(np.all(q >= Q_MIN) and np.all(q <= Q_MAX))

# ---------------- Uji mandiri ----------------
if __name__ == "__main__":
    rng = np.random.default_rng(1)
    np.set_printoptions(precision=4, suppress=True)
    print("FK home (q=0):\n", fk(np.zeros(6)))
    # uji Jacobian vs beda hingga
    q = rng.uniform(Q_MIN, Q_MAX)
    J, eps = jacobian(q), 1e-6
    Jn = np.zeros((3, 6))
    for i in range(6):
        dq = np.zeros(6); dq[i] = eps
        Jn[:, i] = (fk(q+dq)[:3, 3] - fk(q-dq)[:3, 3]) / (2*eps)
    print("galat Jacobian posisi:", np.abs(J[:3] - Jn).max())
    # uji round-trip IK
    ok = tot = 0; worst = 0
    for _ in range(2000):
        q = rng.uniform(Q_MIN, Q_MAX); T = fk(q); tot += 1
        best = None
        for el in (1, -1):
            for sh in (1, -1):
                for wr in (1, -1):
                    s = ik(T, el, sh, wr)
                    if s is None: continue
                    err = np.abs(fk(s) - T).max()
                    if err < 1e-9 and within_limits(s):
                        best = s if best is None else best
        if best is not None: ok += 1
    print(f"IK round-trip: {ok}/{tot} pose menghasilkan solusi valid dalam batas joint")