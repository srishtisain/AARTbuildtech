<?php
// SMTP settings for the website enquiry forms (send-mail.php).
// Mail is sent through Google Workspace (info@aartgroup.in) so it is delivered to the real mailbox.
//
// TO FINISH SETUP: replace 'PASTE-GOOGLE-APP-PASSWORD-HERE' below with a Google App Password.
//   1) Sign in to info@aartgroup.in -> Google Account -> Security -> turn on 2-Step Verification
//   2) Security -> App passwords -> create one (16 letters) -> paste it below (no spaces)
// Do NOT share this file publicly or commit it to Git: it contains the mailbox password.
return [
    'host'       => 'smtp.gmail.com',
    'port'       => 465,
    'secure'     => 'ssl',
    'username'   => 'vikas.intigate@gmail.com',
    'password'   => 'guyrubdzcsgqkomz',
    'from_email' => 'vikas.intigate@gmail.com',   // must be the same mailbox as 'username'
    'from_name'  => 'AART Website',
    'to_email'   => 'info@aartgroup.in',   // where enquiries are delivered
];
