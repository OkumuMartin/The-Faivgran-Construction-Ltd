<?php
// Contact form handler for contact.html
// Returns a short plain-text message that the page shows to the visitor.

// ---------------------------------------------------------------- settings
// 1. REQUIRED: the inbox that receives new enquiries.
$NOTIFY_EMAIL = "youradmin@email.com";
// 2. Sender address. Use an address on your own domain so emails aren't marked as spam.
$FROM_EMAIL = "no-reply@thefaivgran.com";
// 3. Optional: also save enquiries to a MySQL database (leave $DB_NAME empty to skip).
$DB_HOST = "localhost";
$DB_USER = "root";
$DB_PASS = "";
$DB_NAME = "contact_db";   // table: contacts (name, phone, email, message)
// -------------------------------------------------------------------------

header('Content-Type: text/plain; charset=UTF-8');
$FAIL = "Sorry, we couldn't send your message right now. Please WhatsApp us on +254 713 955 456.";

if ($_SERVER["REQUEST_METHOD"] !== "POST") {
    http_response_code(405);
    echo "Please use the contact form.";
    exit;
}

// Spam trap: real visitors never see or fill the "website" field
if (trim($_POST["website"] ?? "") !== "") {
    echo "Your message has been sent successfully! We'll get back to you shortly.";
    exit;
}

$clean = function ($key, $max = 2000) {
    return htmlspecialchars(mb_substr(trim($_POST[$key] ?? ""), 0, $max), ENT_QUOTES, "UTF-8");
};
$name     = $clean("name", 120);
$phone    = $clean("phone", 40);
$email    = trim($_POST["email"] ?? "");
$message  = $clean("message", 5000);
$service  = $clean("service", 120);
$location = $clean("location", 160);
$visit    = $clean("visit_date", 20);
$budget   = $clean("budget", 60);

if ($name === "" || $phone === "" || $email === "" || $message === "") {
    echo "Please fill in your name, phone, email and message.";
    exit;
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    echo "Please enter a valid email address.";
    exit;
}
$email = htmlspecialchars($email, ENT_QUOTES, "UTF-8");

// Project details are added to the top of the message
$details = [];
if ($service !== "")  $details[] = "Project type: $service";
if ($location !== "") $details[] = "Location: $location";
if ($visit !== "")    $details[] = "Preferred visit date: $visit";
if ($budget !== "")   $details[] = "Budget: $budget";
$full = ($details ? "[" . implode(" | ", $details) . "] " : "") . $message;

// 1) Optional database copy
$saved = false;
if ($DB_NAME !== "" && class_exists("mysqli")) {
    mysqli_report(MYSQLI_REPORT_OFF);
    $conn = @new mysqli($DB_HOST, $DB_USER, $DB_PASS, $DB_NAME);
    if (!$conn->connect_error) {
        $conn->set_charset("utf8mb4");
        $stmt = $conn->prepare("INSERT INTO contacts (name, phone, email, message) VALUES (?, ?, ?, ?)");
        if ($stmt) {
            $stmt->bind_param("ssss", $name, $phone, $email, $full);
            $saved = $stmt->execute();
            $stmt->close();
        }
        $conn->close();
    }
}

// 2) Email notification
$rows = "";
foreach (["Name" => $name, "Phone" => $phone, "Email" => $email, "Project type" => $service,
          "Location" => $location, "Preferred visit date" => $visit, "Budget" => $budget] as $label => $value) {
    if ($value !== "") $rows .= "<p><strong>$label:</strong> $value</p>";
}
$body = "<h2>New enquiry from the website</h2>$rows<p><strong>Message:</strong><br>" . nl2br($message) . "</p>";
$headers  = "MIME-Version: 1.0\r\n";
$headers .= "Content-Type: text/html; charset=UTF-8\r\n";
$headers .= "From: The Faiv Gran Website <$FROM_EMAIL>\r\n";
$headers .= "Reply-To: $email\r\n";
$subject = "New website enquiry" . ($service !== "" ? " — $service" : "") . " from $name";
$sent = @mail($NOTIFY_EMAIL, "=?UTF-8?B?" . base64_encode(html_entity_decode($subject, ENT_QUOTES, "UTF-8")) . "?=", $body, $headers);

if ($sent || $saved) {
    echo "Your message has been sent successfully! We'll get back to you shortly to arrange your free site visit.";
} else {
    http_response_code(500);
    echo $FAIL;
}
