SELECT id, name FROM tickets_category ORDER BY id;
SELECT id, username, is_staff, is_superuser FROM auth_user ORDER BY id;
SELECT * FROM tickets_ticket ORDER BY created_at DESC;
SELECT t.id, t.title, t.priority, c.name AS category, u.username AS reporter, t.created_at
FROM tickets_ticket t
JOIN tickets_category c ON t.category_id = c.id
JOIN auth_user u ON t.reporter_id = u.id
ORDER BY t.created_at DESC;
