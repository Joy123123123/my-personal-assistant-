# Termux Setup Guide for Vivo Y20G

This guide provides specific instructions for setting up the Virtual Agent on a Vivo Y20G phone using Termux.

## Prerequisites

### 1. Install Termux
Download and install Termux from [F-Droid](https://f-droid.org/en/packages/com.termux/) (recommended) or GitHub releases.
**Note:** Avoid the Play Store version as it's outdated and may not work properly.

### 2. Initial Termux Setup

After installing Termux, run these commands to update packages and install dependencies:

```bash
# Update package lists
pkg update -y

# Upgrade existing packages
pkg upgrade -y

# Install essential packages for the Virtual Agent
pkg install -y python git

# Optional but recommended packages
pkg install -y clang python-numpy
```

### 3. Grant Storage Access

Allow Termux to access your phone's storage:

```bash
termux-setup-storage
```

Accept the permission prompt that appears.

## Installing the Virtual Agent

### 1. Clone the Repository

```bash
# Navigate to a convenient location
cd ~/storage/shared

# Clone the repository
git clone https://github.com/Joy123123123/my-personal-assistant-.git
cd my-personal-assistant-
```

### 2. Run the Setup Script

The setup script automatically detects Termux and skips incompatible operations:

```bash
bash setup.sh
```

The script will:
- ✓ Verify Python installation
- ✓ Detect Termux environment
- ✓ Skip virtual environment creation (not needed in Termux)
- ✓ Skip pip upgrade (causes issues in Termux)
- ✓ Install required Python packages
- ✓ Create `.env` file from template

### 3. Configure Your API Key

Edit the `.env` file to add your Gemini API key:

```bash
nano .env
```

Replace `your_gemini_api_key_here` with your actual API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

Press `Ctrl+X`, then `Y`, then `Enter` to save and exit.

## Running the Agent

### Command Line Mode

```bash
python agent.py "list files in the current directory"
```

### Web Dashboard Mode

```bash
python app.py
```

Then open your browser and navigate to: `http://localhost:5000`

## Vivo Y20G-Specific Tips

### Storage Optimization

The Vivo Y20G has limited storage (32GB/64GB). To optimize:

1. **Install only essential packages:**
   ```bash
   # Remove unnecessary packages if needed
   pkg uninstall <package-name>
   ```

2. **Clear package cache:**
   ```bash
   pkg clean
   ```

3. **Use external storage:**
   Store the repository in `~/storage/shared` instead of Termux's internal storage.

### Memory Management

The Y20G has 3GB RAM. To avoid memory issues:

1. **Close background apps** before running intensive operations
2. **Monitor memory usage:**
   ```bash
   free -h
   ```

### Common Issues & Solutions

#### Issue: "pip: command not found"
```bash
pkg install python-pip
```

#### Issue: "Unable to install packages"
Make sure you have sufficient storage:
```bash
df -h
```

If storage is low, clean up:
```bash
pkg clean
apt autoremove
```

#### Issue: "Permission denied" errors
Grant storage permissions:
```bash
termux-setup-storage
```

#### Issue: Slow performance
- Close other apps
- Restart Termux
- Consider using lighter alternatives for resource-intensive operations

#### Issue: "google-generativeai" installation fails
Try installing dependencies first:
```bash
pkg install python-numpy clang
pip install --upgrade setuptools wheel
pip install google-generativeai
```

### Battery Optimization

Disable battery optimization for Termux to prevent it from being killed:
1. Go to **Settings** → **Battery** → **Battery Optimization**
2. Find **Termux** and set to **Don't optimize**

### Network Issues

If you experience connectivity issues:
1. Check your internet connection
2. Try switching between WiFi and mobile data
3. Restart Termux

## Maintenance

### Updating the Agent

```bash
cd ~/storage/shared/my-personal-assistant-
git pull
pip install -r requirements.txt --upgrade
```

### Updating Termux Packages

```bash
pkg update && pkg upgrade
```

## Additional Resources

- [Termux Wiki](https://wiki.termux.com/)
- [Termux Community](https://www.reddit.com/r/termux/)
- [Google AI Studio](https://aistudio.google.com/)

## Troubleshooting

If you encounter issues not covered here:
1. Check the main [README.md](README.md)
2. Review Termux logs: `logcat`
3. Open an issue on the GitHub repository
