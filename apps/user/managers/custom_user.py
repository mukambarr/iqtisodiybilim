from django.contrib.auth.models import UserManager


class CustomUserManager(UserManager):
    def _create_user(self, email, password, **extra_fields):
        if not email:
            raise ValueError("Email kiritilishi shart")

<<<<<<< HEAD
        email = self.normalize_email(email.strip()).casefold()
=======
        email = self.normalize_email(email)
>>>>>>> bf840c3d9d545feddae5de32828a5cd34430f05c

        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_user(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", False)
        extra_fields.setdefault("is_superuser", False)
        extra_fields.setdefault("is_active", True)

        if extra_fields["is_staff"]:
            raise ValueError("User is_staff=False bo'lishi kerak")
        
        if extra_fields["is_superuser"]:
            raise ValueError("User is_superuser=False bo'lishi kerak")
        
        if not extra_fields["is_active"]:
            raise ValueError("User is_active=True bo'lishi kerak")

        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if not extra_fields["is_staff"]:
            raise ValueError("Superuser is_staff=True bo'lishi kerak")

        if not extra_fields["is_superuser"]:
            raise ValueError("Superuser is_superuser=True bo'lishi kerak")

        if not extra_fields["is_active"]:
            raise ValueError("Superuser is_active=True bo'lishi kerak")

        return self._create_user(email, password, **extra_fields)
