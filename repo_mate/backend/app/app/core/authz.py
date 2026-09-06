from app.models.user_model import User

# Simple permission mapping: action -> allowed roles
PERMISSIONS = {
    "read": ["user", "admin"],
    "create": ["admin"],
    "update": ["admin"],
    "delete": ["admin"],
}

def is_authorized(actor: User, action: str, **kwargs):
    # Assuming User has a 'role' attribute with a 'name' field
    user_role = getattr(actor, 'role', None)
    if user_role:
        role_name = getattr(user_role, 'name', None)
        if role_name in PERMISSIONS.get(action, []):
            return True
    return False
