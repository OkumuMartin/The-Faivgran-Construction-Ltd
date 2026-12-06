<?php
// Private page: lists contact form messages.
// IMPORTANT: change this password before uploading the site.
$VIEW_USER = "admin";
$VIEW_PASSWORD = "change-this-password";

if (!isset($_SERVER['PHP_AUTH_USER']) ||
    !hash_equals($VIEW_USER, $_SERVER['PHP_AUTH_USER']) ||
    !hash_equals($VIEW_PASSWORD, $_SERVER['PHP_AUTH_PW'] ?? '')) {
    header('WWW-Authenticate: Basic realm="Messages"');
    http_response_code(401);
    echo "Login required.";
    exit;
}
header('X-Robots-Tag: noindex, nofollow');

$servername = "localhost";
$username = "root";
$password = "";
$dbname = "contact_db";

// Connect to the database
$conn = new mysqli($servername, $username, $password, $dbname);

// Check connection
if ($conn->connect_error) {
    die("Connection failed.");
}
$conn->set_charset("utf8mb4");

// Fetch messages
$sql = "SELECT * FROM contacts ORDER BY submitted_at DESC";
$result = $conn->query($sql);
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="robots" content="noindex, nofollow">
    <title>View Messages</title>
    <style>
        body { font-family: system-ui, sans-serif; margin: 24px; color: #121826; }
        h2 { color: #0A1A3F; }
        .table-wrap { overflow-x: auto; }
        table { width: 100%; border-collapse: collapse; }
        th, td { border: 1px solid #E4E7EC; padding: 10px; text-align: left; vertical-align: top; }
        th { background: #0A1A3F; color: #fff; }
        tr:nth-child(even) td { background: #F5F6F8; }
    </style>
</head>
<body>
    <h2>Submitted Messages</h2>
    <div class="table-wrap">
    <table>
        <tr>
            <th>Name</th>
            <th>Phone</th>
            <th>Email</th>
            <th>Message</th>
            <th>Submitted At</th>
        </tr>
        <?php while ($row = $result->fetch_assoc()) { ?>
            <tr>
                <td><?php echo $row["name"]; ?></td>
                <td><?php echo $row["phone"]; ?></td>
                <td><?php echo $row["email"]; ?></td>
                <td><?php echo nl2br($row["message"]); ?></td>
                <td><?php echo htmlspecialchars($row["submitted_at"]); ?></td>
            </tr>
        <?php } ?>
    </table>
    </div>
</body>
</html>
<?php $conn->close(); ?>
