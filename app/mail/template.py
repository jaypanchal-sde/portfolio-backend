from app.schemas.contact import ContactRequest


def owner_email_template(contact: ContactRequest) -> str:
    return f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>New Portfolio Inquiry</title>
</head>
<body style="margin: 0; padding: 0; background-color: #0b0f19; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; -webkit-font-smoothing: antialiased;">

    <!-- Wrapper Table for Outlook/Email Clients -->
    <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="background-color: #0b0f19; padding: 40px 20px;">
        <tr>
            <td align="center">
                
                <!-- Main Container -->
                <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="max-width: 600px; background-color: #111827; border: 1px solid #1f2937; border-radius: 12px; overflow: hidden; box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);">
                    
                    <!-- Header -->
                    <tr>
                        <td style="padding: 32px 32px 20px 32px; border-bottom: 1px solid #1f2937;">
                            <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">
                                <tr>
                                    <td>
                                        <span style="display: inline-block; padding: 6px 12px; background-color: rgba(59, 130, 246, 0.1); border: 1px solid rgba(59, 130, 246, 0.2); border-radius: 9999px; font-size: 12px; font-weight: 600; color: #60a5fa; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 12px;">
                                            New Notification
                                        </span>
                                        <h2 style="margin: 0; color: #ffffff; font-size: 24px; font-weight: 700; letter-spacing: -0.025em;">
                                             New Portfolio Inquiry
                                        </h2>
                                    </td>
                                </tr>
                            </table>
                        </td>
                    </tr>

                    <!-- Content Body -->
                    <tr>
                        <td style="padding: 32px;">
                            <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">
                                
                                <!-- Name Field -->
                                <tr>
                                    <td style="padding-bottom: 24px;">
                                        <p style="margin: 0 0 6px 0; font-size: 12px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: #9ca3af;">Name</p>
                                        <p style="margin: 0; font-size: 16px; color: #f3f4f6; font-weight: 500;">{contact.name}</p>
                                    </td>
                                </tr>

                                <!-- Email Field -->
                                <tr>
                                    <td style="padding-bottom: 24px;">
                                        <p style="margin: 0 0 6px 0; font-size: 12px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: #9ca3af;">Email Address</p>
                                        <p style="margin: 0; font-size: 16px; color: #3b82f6; font-weight: 500;">
                                            <a href="mailto:{contact.email}" style="color: #60a5fa; text-decoration: none; border-bottom: 1px dashed rgba(96, 165, 250, 0.4);">{contact.email}</a>
                                        </p>
                                    </td>
                                </tr>

                                <!-- Service Field -->
                                <tr>
                                    <td style="padding-bottom: 24px;">
                                        <p style="margin: 0 0 6px 0; font-size: 12px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: #9ca3af;">Requested Service</p>
                                        <p style="margin: 0; font-size: 16px; color: #f3f4f6; font-weight: 500;">{contact.service}</p>
                                    </td>
                                </tr>

                                <!-- Message Field -->
                                <tr>
                                    <td>
                                        <p style="margin: 0 0 8px 0; font-size: 12px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; color: #9ca3af;">Message</p>
                                        <div style="background-color: #1f2937; border-radius: 8px; padding: 16px; border: 1px solid #374151;">
                                            <p style="margin: 0; font-size: 15px; line-height: 1.6; color: #e5e7eb; white-space: pre-wrap;">{contact.message}</p>
                                        </div>
                                    </td>
                                </tr>

                            </table>
                        </td>
                    </tr>

                    <!-- Footer -->
                    <tr>
                        <td style="padding: 24px 32px; background-color: #0f172a; border-top: 1px solid #1f2937; text-align: center;">
                            <p style="margin: 0; font-size: 12px; color: #6b7280;">
                                This email was generated from your Portfolio Contact Form.
                            </p>
                        </td>
                    </tr>

                </table>
                
            </td>
        </tr>
    </table>

</body>
</html>
"""