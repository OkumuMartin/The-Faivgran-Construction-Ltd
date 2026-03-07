<?php
// Database connection
$servername = "localhost";
$username = "root";
$password = "";
$dbname = "contact_db";

$conn = new mysqli($servername, $username, $password, $dbname);

// Check connection
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

// Check if data was received via AJAX
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $name = htmlspecialchars($_POST["name"]);
    $phone = htmlspecialchars($_POST["phone"]);
    $email = htmlspecialchars($_POST["email"]);
    $message = htmlspecialchars($_POST["message"]);

    if (!empty($name) && !empty($phone) && !empty($email) && !empty($message)) {
        // Insert into database
        $stmt = $conn->prepare("INSERT INTO contacts (name, phone, email, message) VALUES (?, ?, ?, ?)");
        $stmt->bind_param("ssss", $name, $phone, $email, $message);

        if ($stmt->execute()) {
            // Send email notification
            $to = "youradmin@email.com"; // Replace with your email
            $subject = "New Contact Form Submission";
            $body = "
                <h2>New Contact Form Submission</h2>
                <p><strong>Name:</strong> $name</p>
                <p><strong>Phone:</strong> $phone</p>
                <p><strong>Email:</strong> $email</p>
                <p><strong>Message:</strong> $message</p>
            ";
            $headers = "MIME-Version: 1.0" . "\r\n";
            $headers .= "Content-Type: text/html; charset=UTF-8" . "\r\n";
            $headers .= "From: no-reply@yourwebsite.com" . "\r\n"; // Replace with your domain

            // Send email
            if (mail($to, $subject, $body, $headers)) {
                echo "Your message has been sent successfully! The admin has been notified.";
            } else {
                echo "Message saved, but email notification failed.";
            }
        } else {
            echo "Error: Could not send message.";
        }
        $stmt->close();
    } else {
        echo "All fields are required!";
    }
}

$conn->close();
?>
