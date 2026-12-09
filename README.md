# SDN Group 5 Project

## Project Description

Our group built a Flask web app that pulls the running configuration from a Cisco DevNet device over SSH. The app uses Netmiko to run `show running-config` and saves the output locally. We can then click a numbered button to view a saved configuration in the browser.

The save buttons are split into two groups. Slots 1–3 are on the left, and slots 4–6 are on the right. When you click a slot, the button briefly flashes red so you can tell your click registered.

## Setup

### 1. Open the project in PowerShell

Open PowerShell in the folder that contains `main.py`, `.env.example`, and the `src` folder.

### 2. Install the Python packages

```powershell
py -m pip install flask netmiko python-dotenv
```

### 3. Set up the Cisco DevNet connection

If you still need to create `.env`, copy the example file:

```powershell
Copy-Item -LiteralPath .\.env.example -Destination .\.env
```

Open `.env` and fill in the SSH details from your Cisco DevNet sandbox:

```dotenv
DEVNET_HOST=your-sandbox-hostname
DEVNET_PORT=22
DEVNET_USERNAME=your-sandbox-username
DEVNET_PASSWORD=your-sandbox-password
```

Enter the hostname without `https://`. Use port `22` unless your sandbox shows a different SSH port. Keep your real credentials in `.env` and make sure `.env` is listed in `.gitignore`.

### 4. Run the app

```powershell
py -m flask --app main run --debug
```

Leave PowerShell open and go to [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. Press **Ctrl+C** in PowerShell when you want to stop the app.

## Usage Examples

### Pull a running configuration

Click **Pull running config**. The app connects to the Cisco device, runs `show running-config`, and saves the output locally. Once the page reloads, click a numbered slot to check for the saved configuration.

### View a saved configuration

Click **1** to view save slot 1. The button briefly flashes red, and the center panel shows the saved configuration with its original line breaks. If there is no backup in that slot yet, the panel displays **Save slot 1 is empty.**

### Troubleshoot missing credentials

If PowerShell shows **Missing Credentials**, check that `.env` is next to `main.py` and that `DEVNET_HOST`, `DEVNET_USERNAME`, and `DEVNET_PASSWORD` all have values. Restart Flask after saving the file.