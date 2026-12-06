<?php
// Contact form handler for contact.html
// Returns a short plain-text message that the page shows to the visitor.
header('Content-Type: text/plain; charset=UTF-8');

if ($_SERVER["REQUEST_METHOD"] !== "POST") {
    http_response_code(405);
    echo "Please use the contact form.";
    exit;
}

// Database connection
$servername = "localhost";
$username = "root";
$password = "";
$dbname = "contact_db";

$conn = @new mysqli($servername, $username, $password, $dbname);

// Check connection (don't show server details to visitors)
if ($conn->connect_error) {
    http_response_code(500);
    echo "Sorry, we couldn't send your message right now. Please WhatsApp us on +254 713 955 456.";
    exit;
}
$conn->set_charset("utf8mb4");

$name    = htmlspecialchars(trim($_POST["name"] ?? ""));
$phone   = htmlspecialchars(trim($_POST["phone"] ?? ""));
$email   = trim($_POST["email"] ?? "");
$message = htmlspecialchars(trim($_POST["message"] ?? ""));
$service = htmlspecialchars(trim($_POST["service"] ?? ""));

// Spam trap: real visitors never see or fill the "website" field
if (trim($_POST["website"] ?? "") !== "") {
    echo "Your message has been sent successfully! We'll get back to you shortly.";
    $conn->close();
    exit;
}
if ($service !== "") {
    $message = "[Project type: $service] " . $message;
}

if ($name === "" || $phone === "" || $email === "" || $message === "") {
    echo "All fields are required!";
    $conn->close();
    exit;
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    echo "Please enter a valid email address.";
    $conn->close();
    exit;
}
$email = htmlspecialchars($email);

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
    $headers .= "From: no-reply@thefaivgran.com" . "\r\n";
    $headers .= "Reply-To: " . $email . "\r\n";

    if (@mail($to, $subject, $body, $headers)) {
        echo "Your message has been sent successfully! We'll get back to you shortly.";
    } else {
        echo "Message saved successfully! We'll get back to you shortly.";
    }
} else {
    echo "Error: Could not send message. Please WhatsApp us on +254 713 955 456.";
}
$stmt->close();
$conn->close();
