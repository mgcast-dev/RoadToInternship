NotifyApp — Project Documentation & Skill Portfolio

1. Project Overview & Value Proposition

NotifyApp is a specialized Android application built with React Native and Native Android (Kotlin) components. Its core purpose is to solve a specific gap in Android's native notification filtering: enabling VIP Contact Bypassing during Do Not Disturb (DND) mode.

While iOS provides native per-contact bypass options within its system Focus settings for third-party messaging apps like WhatsApp, Android’s native DND often treats third-party app notifications on an all-or-nothing basis. NotifyApp bridges this gap by intercepting incoming notifications, evaluating whether the sender is marked as a VIP contact, and triggering an audible or haptic alert even when the device is silenced.

2. System Architecture & Technical Flow

┌────────────────────────────────────────────────────────┐
│                   Android OS Layer                     │
└──────────────────────────┬─────────────────────────────┘
                           │ Incoming Notification (WhatsApp, etc.)
                           ▼
┌────────────────────────────────────────────────────────┐
│         Android Native (Kotlin) Engine                 │
│                                                        │
│  ┌──────────────────────────────────────────────────┐  │
│  │ NotificationListenerService                      │  │
│  │  - Intercepts notification payloads              │  │
│  │  - Checks target app & sender identity           │  │
│  └───────────────────────┬──────────────────────────┘  │
│                          │                             │
│                          ▼                             │
│  ┌──────────────────────────────────────────────────┐  │
│  │ Shared Data & Storage                            │  │
│  │  - Reads VIP rules via Android SharedPreferences │  │
│  └───────────────────────┬──────────────────────────┘  │
│                          │                             │
│                          ▼                             │
│  ┌──────────────────────────────────────────────────┐  │
│  │ Audio / Haptic Overrider                         │  │
│  │  - Bypasses system DND policy & plays alert      │  │
│  └──────────────────────────────────────────────────┘  │
└──────────────────────────┬─────────────────────────────┘
                           │ Native Bridge / Sync
                           ▼
┌────────────────────────────────────────────────────────┐
│             React Native / UI Layer                    │
│  - VIP Contact List Management                         │
│  - Configuration & User Interface                      │
│  - Permission Status & Onboarding UX                   │
└────────────────────────────────────────────────────────┘


3. Current Project State & Technical Implementation

✅ Completed & Functional Features

Hybrid Native-Bridge Architecture: Integrated React Native UI seamlessly with an Android native background service (NotificationListenerService).

Cross-Process Data Persistence: Stored and synchronized VIP contact lists using native SharedPreferences, accessible by both the JavaScript thread and native Kotlin services.

Notification Interception: Configured Android intent filters and listener services to read incoming notification headers (title, body, sender).

Direct Audio/Vibration Override: Implemented high-priority alert triggers capable of overriding standard system volume profiles during active debugging sessions.

Release Build Pipeline: Configured Android keystore generation, Gradle release variants, and ProGuard optimization workflows for standalone APK generation (--mode=release).

⚠️ Current Identified Bottlenecks & Required Enhancements

System Battery Optimization (Doze Mode): When running untethered from ADB/USB debuggers, Android's Doze Mode suspends background processes. The app currently requires manual exclusion from battery optimization (Unrestricted status).

Service Lifecycle Resilience: The notification listener can be unbound by the OS if the user forcibly swipes the app away from the Recents menu.

Fix in Progress: Implementing START_STICKY, onTaskRemoved auto-rebind logic, and converting the listener into an official Foreground Service with a persistent low-priority status bar notification.

4. Skills & Competencies Demonstrated

A. Mobile Architecture & Hybrid Development

React Native & Native Bridge Interoperability: Ability to connect modern JavaScript/TypeScript frontends with native Android Kotlin code, moving beyond basic cross-platform templates to build hardware- and system-level tools.

Android OS Native Systems: Deep understanding of internal Android mechanics, including NotificationListenerService, SharedPreferences, AudioManager, and System Policy Access.

Lifecycle & Memory Management: Knowledge of how Android treats processes across various power states (Active, Background, Recents Clearance, and Doze Mode).

B. Problem Solving & Product Strategy

Platform Gap Analysis: Ability to evaluate OS-level feature differences (comparing iOS Focus modes with Android DND limitations) to identify real-world product opportunities.

User-Centric Technical Design: Balancing complex background system tasks with a clean, low-friction user experience (UX).

C. DevOps, Build Systems & Release Engineering

Android Build Pipelines: Proficient in configuring Gradle builds, handling debug vs. release build variants (run-android --mode=release), running ./gradlew clean, and managing keystore cryptographic signing.

Code Optimization & Obfuscation Awareness: Understanding of ProGuard/R8 rules and how bytecode optimization can impact native Java/Kotlin reflection and bridge interfaces in production binaries.

5. Next Steps Roadmap

Service Promotion: Wrap the Kotlin listener in an Android Foreground Service to guarantee execution longevity when disconnected from power or USB debugging.

Permission UX Flow: Implement explicit in-app prompts for requesting Notification Access, Do Not Disturb Access (Policy Access), and Battery Optimization Exclusion.

Manufacturer Specific Guidance: Create visual guides within the app to direct users on OEM-specific settings (Xiaomi Autostart, Samsung Device Care, Huawei App Launching).