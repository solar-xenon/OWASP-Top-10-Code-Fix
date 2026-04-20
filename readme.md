# OWASP Top 10 – Code Fixes and Explanations

This project goes through all 10 OWASP Top 10 vulnerabilities.  
Each section has:
- the insecure code
- what’s wrong with it
- the fixed code
- how the fix solves the problem
- a link to the OWASP page

Everything is kept simple and straight to the point.

---

## 1. Broken Access Control

### What was wrong
Both examples let anyone access another user’s data just by changing the ID in the URL.  
There was no check to make sure the logged‑in user is allowed to see that data.

### How it’s fixed
I added checks to make sure the user can only access their own account unless they are an admin.

### OWASP Reference
https://owasp.org/Top10/A01_2021-Broken_Access_Control/

---

## 2. Cryptographic Failures

### What was wrong
The Java code used MD5 and the Python code used SHA‑1.  
Both are old, fast, and easy to crack.  
No salt, no work factor.

### How it’s fixed
I switched both to bcrypt, which is slow, salted, and made for passwords.

### OWASP Reference
https://owasp.org/Top10/A02_2021-Cryptographic_Failures/

---

## 3. Injection

### What was wrong
The Java code built SQL using string concatenation → SQL injection.  
The Node.js code trusted user input in a MongoDB query → NoSQL injection.

### How it’s fixed
Java now uses prepared statements.  
Node.js now validates the username so attackers can’t send MongoDB operators.

### OWASP Reference
https://owasp.org/Top10/A03_2021-Injection/

---

## 4. Insecure Design

### What was wrong
The password reset endpoint let anyone reset any user’s password just by knowing their email.  
No token, no verification, no hashing.

### How it’s fixed
I added a real reset flow using a signed token and hashed passwords.

### OWASP Reference
https://owasp.org/Top10/A04_2021-Insecure_Design/

---

## 5. Security Misconfiguration  
*(Not directly in the assignment, but covered by other categories)*

---

## 6. Vulnerable and Outdated Components  
*(Not directly in the assignment)*

---

## 7. Identification and Authentication Failures

### What was wrong
The code compared plaintext passwords.  
This means passwords are stored in plaintext or reversible form.

### How it’s fixed
I switched it to bcrypt password checking.

### OWASP Reference
https://owasp.org/Top10/A07_2021-Identification_and_Authentication_Failures/

---

## 8. Software and Data Integrity Failures

### What was wrong
The HTML file loaded a script from a CDN with no integrity check.  
If the CDN is hacked, the attacker controls your site.

### How it’s fixed
I added Subresource Integrity (SRI) and version pinning.

### OWASP Reference
https://owasp.org/Top10/A08_2021-Software_and_Data_Integrity_Failures/

---

## 9. Security Logging and Monitoring Failures  
*(Not directly in the assignment)*

---

## 10. Server-Side Request Forgery (SSRF)

### What was wrong
The Python code let the user enter any URL and the server would fetch it.  
Attackers can hit internal services.

### How it’s fixed
I added URL validation, blocked private IPs, and added an allowlist.

### OWASP Reference
https://owasp.org/Top10/A10_2021-Server-Side_Request_Forgery_(SSRF)/

---

## How to Use This Repo
Each folder has:
- the insecure code
- the secure code

Everything matches the OWASP category names.

---

## Optional Video
A short 1‑minute walkthrough can just show:
- insecure file
- secure file
- quick explanation of the fix
