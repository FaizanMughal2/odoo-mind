---
title: Follow-up on invoices
source_url: https://www.odoo.com/documentation/20.0/applications/finance/accounting/payments/follow_up.html
module: accounting
license: CC BY-SA 4.0, (c) Odoo S.A. Source: https://github.com/odoo/documentation
---

# Follow-up on invoices

Follow-up messages can be sent to customers when payments are overdue. Odoo helps identify late
payments and allows scheduling and sending the appropriate reminders using **follow-up actions**
according to the number of overdue days. Follow-ups can be sent through different methods, including
email, WhatsApp message, SMS, or post.

**See also:**
  - [Odoo Tutorials: Payment Follow-up](https://www.youtube.com/watch?v=WgtcfHFvIZo)
  - Payment terms

## Configuration

To enable **follow-up** actions, go to **Accounting > Configuration > Settings**. In the **Customer Invoices** section, enable **Automatic Invoice Reminders**, and **Save**.

Once saved, a **Manage your automatic reminders** option appears to configure the settings
of automatic invoice reminders. In the reminders settings, click an existing reminder to modify it
or **New** to create new ones:

- **Remind**: enter the amount of days **before due date** or **after due date** when the reminder should be sent;

**Notification**

Select how the reminder should be sent. Multiple reminder actions can be selected
simultaneously.

    - **Email**: tick to send the reminder by email. Ticking this field allows the
selection of an **Email Template**.
    - **WhatsApp**: tick to send the reminder via WhatsApp. Ticking this field allows the
selection of a **WhatsApp Template**.
    - **SMS**: tick to send the reminder by SMS. Ticking this field allows the selection
of a **Sms Template**.
    - **Letter**: tick to send the reminder by email. Ticking this field allows the
selection of an **Email Template**.

**Activity**

Combine an activity with a reminder by enabling
**Schedule Activity**.

    - **Responsible**: determines the person in charge of the follow-up action.
    - **Activity Type**: the type of activity (e.g.; calling, sending an email, etc.).
    - **Summary**: summary of the activity reason and goal.
    - **Activity Notes**: enter any additional note if necessary.

**Note:**
  - Sending letters and WhatsApp or SMS messages in Odoo requires In-App Purchase (IAP) credit or tokens. WhatsApp or SMS messages requires
a valid phone number on the contact's form.

**See also:**
  - Email, WhatsApp, and SMS templates.

## Invoice follow-ups

**Note:**
Reconcile all bank transactions before starting the follow-up process to avoid sending reminders
for invoices that have already been paid.

To view all overdue invoices, go to **Accounting > Customers > Invoices**. In the
**Invoices** list view, click into the search bar and filter on **Overdue**.

### Follow-ups for one customer

For a detailed overview of a customer's invoice follow-up status, go to **Accounting > Customers > Customers**. Open the customer's form and click the **Accounting** tab. In
the **Invoice follow-ups** section, click on the different levels to view the
**Follow-up Status** of each level. If actions are needed, click **Overdue Invoices** to have a detailed list of the overdue invoices.

Additional options can be set:

- **Reminders**: These are either **Automatic** or **Manual**.
- **Next reminder**: The date by which the next follow-up actions should be taken is
automatically set when follow-ups are processed, but can be manually adjusted if needed.
- **Responsible**: The user who handles the follow-up actions.

To manually send a payment reminder to a customer, click **Send** and select the actions in
the **Send and Print** window:

- **Print**
- **Email**
- **WhatsApp**
- **Sms**
- **By post**

Enable the **Attach Invoices** option, and change the **Content Template**,
**WhatsApp Template**, or **Phone** if needed. Then, click **Send** or
**Send & Print** to send the follow-up report.

**Note:**
  - The contact information on the invoice or the contact form is used to send the reminder.
  - The chatter keeps a full record of all follow-up actions.
  - If an invoice is missing from a payment reminder, make sure the invoice's status is
**Sent**. Payment reminders cannot be sent for unsent invoices.

**See also:**
In app purchase

### Follow-ups for all customers due for action

After setting up the additional follow-up options, review which customers have
overdue invoices or require follow-up. To do so, go to **Accounting > Customers > Customers**. In the **Customers** kanban view, click the search bar and filter by
**Overdue Invoices** or **Requires Follow-up**.

To take follow-up actions for all relevant customers, switch to the list view and select the
customers requiring follow-up. Then, click **(Actions)** and select
**Process Follow-ups** to send them the follow-up report.

## Reports

### Customer statement

To get a comprehensive overview of a customer's account status, click the **Customer Statement** smart button on the customer's form. This statement corresponds to the Partner Ledger report's portion specific to that customer.

To send it to the customer, click **Send**, change the **Email Template** if needed,
and click **Print & Send**.

To view the customer statements for multiple customers at once, select the customers from the
**Customers** list view, click **(Actions)**, and select
**Open Customer Statements**.

Click **PDF** or **XLSX** to generate a PDF or XLSX file, respectively.

### Follow-up report

To get a complete overview of a customer's due invoices, separating those that are due from those
that are overdue, click the Customer Statement
smart button on the customer's form. Then, click **Report: Customer Statement** and select **Follow-Up Report**.

To view the follow-up report for all customers at once, go to **Accounting > Reporting > Partner Ledger**. Then, click **Report:** and select
**Follow-Up Report**.

Click **PDF** or **XLSX** to generate a PDF or XLSX file, respectively.
