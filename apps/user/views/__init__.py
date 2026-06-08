from .change_email import ChangeEmailView  # noqa: F401
from .change_password import ChangePasswordView  # noqa: F401
from .change_profile import ChangeProfileView  # noqa: F401
from .delete_account import DeleteAccountView  # noqa: F401
from .login import LoginView  # noqa: F401
from .logout import CustomLogoutView  # noqa: F401
from .profile import ProfileView  # noqa: F401
from .register import RegisterView  # noqa: F401
from .verify_email import VerifyEmailView, VerifyEmailSentView  # noqa: F401
from .resend_verify_email import ResendVerifyEmailView  # noqa: F401
from .confirm_change_email import ConfirmEmailChangeView  # noqa: F401
from .change_email_sent import ChangeEmailSentView  # noqa: F401
from .resend_change_email_verify_link import ResendChangeEmailView  # noqa: F401
from .two_fa_toggle import ToggleTwoFactorAuth  # noqa: F401
from .two_fa_verify import TwoFAVerifyView  # noqa: F401
from .two_fa_resend import TwoFAResendView  # noqa: F401
