# Insecure: No verification, no token, no hashing — anyone can reset any password

@app.route('/reset-password', methods=['POST'])
def reset_password():
    email = request.form['email']
    new_password = request.form['new_password']

    user = User.query.filter_by(email=email).first()
    user.password = new_password  # Plaintext assignment
    db.session.commit()

    return 'Password reset'
