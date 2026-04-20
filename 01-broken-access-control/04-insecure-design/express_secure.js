// Secure: Enforces authorization and prevents IDOR

app.get('/profile/:userId', (req, res) => {
    const requestedId = req.params.userId;
    const currentUserId = req.user.id; // set by auth middleware

    // Only allow access to own profile unless admin
    if (requestedId !== currentUserId && req.user.role !== 'admin') {
        return res.status(403).json({ error: 'Access denied' });
    }

    User.findById(requestedId, (err, user) => {
        if (err) return res.status(500).send(err);
        if (!user) return res.status(404).json({ error: 'User not found' });
        res.json(user);
    });
});
