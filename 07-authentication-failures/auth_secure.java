// Secure: Uses BCrypt to verify hashed passwords

import org.mindrot.jbcrypt.BCrypt;

String inputPassword = request.getParameter("password");
String storedHash = user.getPasswordHash(); // Stored using BCrypt

if (BCrypt.checkpw(inputPassword, storedHash)) {
    // Login success
} else {
    // Login failure
}
