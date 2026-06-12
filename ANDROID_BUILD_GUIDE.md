# Running Medical Store Inventory on Android

This guide walks you through building and running the app on an Android phone using Briefcase.

## Prerequisites: System Setup

You need to install three key components:

### 1. Java Development Kit (JDK)

Download and install JDK 11 or later:
- Visit: https://www.oracle.com/java/technologies/downloads/
- Download **JDK 21** (Latest LTS version recommended)
- Run the installer and complete the installation
- **Add Java to PATH:**
  - Open: Settings → Environment Variables
  - Click "Environment Variables"
  - Add to System PATH: `C:\Program Files\Java\jdk-21\bin`
  - Restart PowerShell to apply changes
  - Verify: `java -version`

### 2. Android SDK

Download Android Studio (easiest method):
- Visit: https://developer.android.com/studio
- Install Android Studio
- Open Android Studio and complete setup
- When prompted, install:
  - Android SDK (API level 31+)
  - Android NDK (for native code compilation)
  - Android SDK Build-Tools

**Set environment variables:**
```powershell
# In PowerShell (Administrator):
[Environment]::SetEnvironmentVariable("ANDROID_HOME", "C:\Users\YOUR_USERNAME\AppData\Local\Android\Sdk", "User")
[Environment]::SetEnvironmentVariable("ANDROID_SDK_ROOT", "C:\Users\YOUR_USERNAME\AppData\Local\Android\Sdk", "User")
[Environment]::SetEnvironmentVariable("ANDROID_NDK", "C:\Users\YOUR_USERNAME\AppData\Local\Android\Sdk\ndk\27.0.11718014", "User")
```

Replace `YOUR_USERNAME` with your actual Windows username and `27.0.11718014` with your installed NDK version.

**Verify setup:**
```bash
adb version
```

### 3. Connect Android Phone

**Enable Developer Mode on your phone:**
1. Go to Settings → About Phone
2. Tap "Build Number" 7 times
3. Go to Settings → Developer Options
4. Enable "USB Debugging"
5. Connect via USB cable

**Verify connection:**
```bash
adb devices
```

You should see your device listed.

## Building the App for Android

### Step 1: Build the APK

```bash
cd MedicalStoreInventory
briefcase build android
```

This creates an APK file ready for Android devices. Progress may take 5-15 minutes.

### Step 2: Deploy to Your Phone

**Option A: Automatic Deployment (Recommended)**
```bash
briefcase run android
```

This builds, installs, and launches the app on your connected phone.

**Option B: Manual Installation**
```bash
briefcase build android
briefcase package android
```

Then transfer the APK to your phone or use:
```bash
adb install build/android/gradle/medical_store_inventory/build/outputs/apk/release/*.apk
```

## After Installation

The app will appear in your phone's app launcher as **"Medical Store Inventory"**.

- Tap to launch
- Grant permissions if prompted
- Use image scanner, add inventory, and view alerts exactly as on desktop

## Troubleshooting

### "java" command not found
- Restart PowerShell after adding Java to PATH
- Verify: `java -version` should show version info

### "adb" command not found
- Ensure `ANDROID_SDK_ROOT` is set correctly
- Check: `$env:ANDROID_SDK_ROOT\platform-tools\adb.exe --version`
- Add `platform-tools` to PATH if needed

### "No devices found"
- Connect USB cable and enable USB Debugging on phone
- Try: `adb devices` to verify connection
- If still not showing, reinstall ADB drivers on Windows

### Gradle build fails
- Ensure Android SDK API 31+ is installed
- Ensure Android NDK is installed
- Clear cache: `briefcase build android --update-requirements`

### "pytesseract" not found on device
- Tesseract OCR requires native libraries
- The app handles this gracefully - if OCR fails, manually enter medicine info
- For production, consider backend OCR API instead

## Performance Tips

- Android version 10+ recommended for best performance
- Ensure 100 MB free storage for app installation
- Database (`inventory.db`) is stored locally on the phone

## Building APK for Distribution

To create a release APK for the Google Play Store:

```bash
briefcase package android
```

This generates a signed release APK ready for distribution.

## Further Resources

- [Briefcase Android Documentation](https://briefcase.readthedocs.io/en/latest/how-to/platforms/android/index.html)
- [Android Studio Setup Guide](https://developer.android.com/studio/install)
- [Toga on Android](https://toga.readthedocs.io/en/latest/reference/platforms/android/index.html)
