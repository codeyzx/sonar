import os

# ✅ FIX D1 — Hardcoded credential dihapus.
# Password diambil dari environment variable, bukan di-hardcode.
# Set via: export ADMIN_PASSWORD="your_secret_here"
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")


def authenticate(username: str, password: str, role: str = None) -> bool:
    """
    Memvalidasi kredensial pengguna.

    Args:
        username: Username pengguna.
        password: Password yang akan divalidasi.
        role: Peran pengguna (digunakan untuk logging/audit di masa depan).

    Returns:
        True jika autentikasi berhasil, False jika gagal.
    """
    # ✅ FIX D4 — Nested if 3 lapis diganti dengan guard clause (early return).
    # Cognitive Complexity turun drastis, alur lebih mudah dibaca.
    if username is None or password is None:
        return False

    if ADMIN_PASSWORD is None:
        raise EnvironmentError(
            "ADMIN_PASSWORD environment variable is not set. "
            "Authentication cannot proceed."
        )

    # ✅ FIX D3 — Parameter role sekarang digunakan (minimal untuk logging/audit).
    # Bisa dikembangkan lebih lanjut untuk role-based access control.
    authenticated = password == ADMIN_PASSWORD

    if authenticated and role:
        # Placeholder: log audit trail berdasarkan role
        _log_auth_attempt(username, role, success=True)

    return authenticated


def _log_auth_attempt(username: str, role: str, success: bool) -> None:
    """
    Mencatat percobaan autentikasi untuk audit trail.

    Args:
        username: Username yang mencoba login.
        role: Peran yang diklaim pengguna.
        success: Apakah autentikasi berhasil.
    """
    # ✅ FIX D2 — Variabel 'status' yang sebelumnya unused kini diganti dengan
    # implementasi logging yang nyata, bukan sekadar placeholder yang tidak dipakai.
    status = "SUCCESS" if success else "FAILED"
    # Dalam produksi, gunakan modul logging bukan print:
    # logging.info("Auth attempt | user=%s | role=%s | status=%s", username, role, status)
    print(f"[AUTH AUDIT] user={username} | role={role} | status={status}")

    # ✅ FIX D5 — Tidak ada lagi unreachable code.
    # Statement print() yang sebelumnya ada setelah return sudah dihapus.
