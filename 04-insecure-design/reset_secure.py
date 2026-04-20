# Secure: Token-based password reset + hashed passwords

from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
from werkzeug.security import generate_password_hash

serializer = URLSafeTimedSerializer(app.config['SECRET_KEY'])

@app.route('/reset-password', methods=['POST'])
def reset_password():
    token = request.form['token']
    new_password = request.form['new_password']

    try:
        data = serializer.loads(token, max_age=3600)  # Token expires in 1 hour
        email = data['email']
    except (BadSignature, SignatureExpired):
        return 'Invalid or expired token', 400

    user = User.query.filter_by(email=email).first()
    if not user:
        return 'User not found', 404

    # Store hashed password
    user.password = generate_password_hash(new_password)
    db.session.commit()

    return 'Password reset'
