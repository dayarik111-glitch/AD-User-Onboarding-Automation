
# AD User Onboarding Automation

## Project Overview

This project demonstrates an automated Active Directory onboarding workflow using Python, PyAD, and PowerShell. The automation continuously monitors a staging Organizational Unit (OU) named **New-Hires**, identifies newly created user accounts, assigns a baseline security group, and automatically moves those users into the **Employees** Organizational Unit.

The goal of this project is to reduce repetitive administrative tasks, standardize user provisioning procedures, and support security best practices by ensuring new accounts receive baseline access before role-based access controls are assigned. This supports least-privilege access principles by ensuring newly provisioned accounts receive standardized baseline access before department-specific permissions are granted.


---

## Business Problem

User onboarding is a routine but important administrative task in many organizations. Manually assigning security groups and moving users between Organizational Units can be time-consuming and may lead to inconsistencies if steps are missed.

This project addresses that challenge by automating part of the onboarding process. Newly provisioned accounts placed in the **New-Hires** OU are automatically processed, assigned baseline access, and moved into the production employee environment.

---

## Solution

The automation performs the following actions:

1. Monitors the **New-Hires** Organizational Unit.
2. Detects newly created Active Directory user accounts.
3. Adds users to the **Standard_Access** security group.
4. Uses PowerShell to move users into the **Employees** Organizational Unit.
5. Continuously scans every 10 seconds for newly provisioned accounts.

This creates a consistent onboarding workflow while reducing manual administrative effort.

---

## Technologies Used

* Python
* PyAD
* PowerShell
* Active Directory
* Windows Server
* Organizational Units (OUs)
* Security Groups

---

## Workflow

```text
User Account Created
        │
        ▼
New-Hires OU
        │
        ▼
Python Automation Detects User
        │
        ▼
Assign Standard_Access Group
        │
        ▼
Move User to Employees OU
        │
        ▼
Ready for Department-Specific RBAC
```

---

## Security Considerations

This project supports security best practices by implementing a standardized onboarding process.

Rather than immediately assigning department-specific permissions, newly provisioned accounts first receive baseline access through a designated security group. This approach supports structured user provisioning and prepares accounts for future role-based access control (RBAC) assignments.

Key concepts demonstrated include:

* User provisioning
* Security group management
* Access control administration
* Organizational Unit management
* Standardized onboarding workflows
* Automation of administrative processes

---

## Python Automation Script

The automation was developed using Python and leverages the PyAD library to interact with Active Directory. PowerShell is used to execute Active Directory object movement operations.

The script continuously monitors the staging Organizational Unit and automatically processes newly created users.

### Script Overview

![Automation Script Part 1](screenshots/04-automation-script.PNG)

### Script Continuation

![Automation Script Part 2](screenshots/05-automation-script.PNG)

---

## Demonstration: Single User Onboarding

### Existing Employee Environment

The Employees Organizational Unit contains existing user accounts before onboarding begins.

![Existing Employees](screenshots/01-existing-employees-ou.PNG)

### Create New User

A new user account is created inside the New-Hires Organizational Unit.

![New User Creation](screenshots/02-new-user-created.PNG)

### User Creation Completed

The new user account is finalized and placed into the New-Hires OU.

![User Creation Complete](screenshots/03-user-creation-complete.PNG)

### Automation Processing

The automation detects the newly created account, assigns baseline access, and prepares the account for movement.

![Single User Processing](screenshots/06-single-user-processing.PNG)

### New-Hires OU Cleared

The New-Hires Organizational Unit is now empty because the account has been processed.

![New-Hires Empty](screenshots/07-new-hires-ou-empty.PNG)

### User Successfully Moved

The user account has been automatically transferred into the Employees Organizational Unit.

![User Moved](screenshots/08-user-moved-to-employees.PNG)

---

## Demonstration: Multiple User Processing

To demonstrate scalability, multiple user accounts were added to the New-Hires Organizational Unit.

### Multiple Users Created

![Multiple Users Created](screenshots/09-multiple-users-created.PNG)

### Automation Processing Multiple Users

The automation processes each account sequentially.

![Multiple Users Processing](screenshots/10-multiple-users-processing.PNG)

### Multiple Users Successfully Moved

All users are successfully moved into the Employees Organizational Unit after receiving baseline access.

![Multiple Users Complete](screenshots/11-multiple-users-complete.PNG)

---

## Skills Demonstrated

* Active Directory Administration
* User Provisioning
* Organizational Unit Management
* Security Group Management
* PowerShell Automation
* Python Scripting
* IT Process Automation
* Access Control Concepts
* Windows Server Administration
* Troubleshooting and Testing

---

## Future Enhancements

Potential future improvements include:

* Automated email notifications
* Logging and audit reporting
* Department-based security group assignment
* CSV-based bulk onboarding
* Integration with HR onboarding systems
* Automated account validation and error handling

---

## Author

Developed by Dayarik Saldivar
