class User:
    @staticmethod
    def create(user_id, name, email, role="Student"):
        if not user_id or not name or not email:
            raise ValueError("User ID, name and email are required")

        if role not in ["Student", "Faculty"]:
            raise ValueError("Invalid user role")

        return {
            "user_id": user_id,
            "name": name,
            "email": email,
            "role": role,
            "active_loans": 0
        }
