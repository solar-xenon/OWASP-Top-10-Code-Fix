# Secure: Requires login + enforces ownership or admin role

from flask_login import login_required, current_user
from flask import abort, jsonify

@app.route('/account/<int:user_id>')
@login_required
def get_account(user_id):
    # Only allow access to own account unless admin
    if user_id != current_user.id and not getattr(current_user, "is_admin", False):
        abort(403)

    user = db.query(User).filter_by(id=user_id).first()
    if not user:
        abort(404)

    return jsonify(user.to_dict())
