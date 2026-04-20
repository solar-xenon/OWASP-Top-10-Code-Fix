// Secure: Uses BCrypt (salted, slow, adaptive)

import org.mindrot.jbcrypt.BCrypt;

public class SecureHash {

    public static String hashPassword(String password) {
        String salt = BCrypt.gensalt(12); // work factor
        return BCrypt.hashpw(password, salt);
    }

    public static boolean verifyPassword(String password, String hashed) {
        return BCrypt.checkpw(password, hashed);
    }
}
