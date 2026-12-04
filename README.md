### Clinic Management

The Clinic Management workspace in Frappe Desk gives System Managers access to these modules.

| Module | Workflow |
| --- | --- |
| Patient Registration | Register patients and maintain their contact details. |
| Appointments | Book practitioner visits and track appointment status. |
| Encounters | Record clinical notes, assessment, and care plans for scheduled visits or walk-ins. |
| Pharmacy and Inventory | Receive and dispense stock through submitted movements and review stock on hand. |
| Laboratory | Place patient test orders, record results, and track order status. |
| Billing | Create itemized invoices and enter the amount received to calculate the outstanding balance. |
| Reporting | Review appointment schedules, pharmacy stock, lab order status, and outstanding invoices. |

### Installation

You can install this app using the [bench](https://github.com/frappe/bench) CLI:

```bash
cd $PATH_TO_YOUR_BENCH
bench get-app $URL_OF_THIS_REPO --branch develop
bench install-app clinic_management
```

On a site that already has the app installed, run the migration after updating the code.

```bash
bench --site <site> migrate
```

Open **Clinic Management** in Desk. Patient registration comes first. From there you can create an appointment or record a walk-in encounter. Lab orders, stock dispensing, and invoices can link to the encounter.

To run the workflow tests on a test site with the app installed and tests enabled, use the following command.

```bash
bench --site <test-site> run-tests --app clinic_management
```

### Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/clinic_management
pre-commit install
```

Pre-commit is configured to use the following tools for checking and formatting your code:

- ruff
- eslint
- prettier
- pyupgrade

### CI

This app can use GitHub Actions for CI. The following workflows are configured:

- CI: Installs this app and runs unit tests on every push to `develop` branch.
- Linters: Runs [Frappe Semgrep Rules](https://github.com/frappe/semgrep-rules) and [pip-audit](https://pypi.org/project/pip-audit/) on every pull request.


### License

mit
