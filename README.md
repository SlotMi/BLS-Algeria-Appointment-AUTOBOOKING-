<div align="center">

<br/>

<img src="https://readme-typing-svg.demolab.com/?font=JetBrains+Mono&size=21&pause=1000&color=6AA9FF&center=true&vCenter=true&width=680&lines=BLS+Spain+Algeria+Slot+Booking;Algiers+%7C+Oran+Visa+Centers;Telegram+%2B+WhatsApp+Instant+Alerts;Selfie+%26+Captcha+Bypass+Engine" alt="Typing SVG"/>

<br/><br/>

<img src="https://img.shields.io/badge/STATUS-ACTIVE-7FD8B5?style=for-the-badge&labelColor=0F2744"/>
<img src="https://img.shields.io/badge/TARGET-BLS%20ALGERIA-3F7FE0?style=for-the-badge&labelColor=0F2744"/>
<img src="https://img.shields.io/badge/PLATFORM-WINDOWS-0078D6?style=for-the-badge&logo=windows&logoColor=white&labelColor=0F2744"/>
<img src="https://img.shields.io/badge/BUILT%20WITH-ELECTRON-6AA9FF?style=for-the-badge&logo=electron&logoColor=black&labelColor=0F2744"/>

<br/>

<img src="https://img.shields.io/github/v/release/SoftwaresHug/BLS-Algeria-Appointment-AUTOBOOKING-?style=for-the-badge&label=LATEST%20RELEASE&color=3F7FE0&labelColor=0F2744"/>
<img src="https://img.shields.io/github/downloads/SoftwaresHug/BLS-Algeria-Appointment-AUTOBOOKING-/total?style=for-the-badge&label=DOWNLOADS&color=6AA9FF&labelColor=0F2744"/>
<img src="https://img.shields.io/github/stars/SoftwaresHug/BLS-Algeria-Appointment-AUTOBOOKING-?style=for-the-badge&color=F0B36A&labelColor=0F2744"/>

</div>

<br/>

## 🧭 What is SlotMi (BLS Algeria)?

**SlotMi - BLS Algeria Edition** is a specialized desktop automation engine engineered to monitor BLS Spain Algeria visa appointment portals 24/7, detect newly released appointment slots instantly, and secure bookings automatically — across **multiple accounts, visa categories, and centers (Algiers and Oran) concurrently.**

The instant an appointment slot opens or a booking is secured, you receive **real-time alerts on Telegram and WhatsApp** — eliminating manual monitoring and repetitive screen refreshing.

<br/>

## ⚡ Core Features

| | Feature | Description |
|---|---|---|
| 🟢 | **Automatic Booking Engine** | Continuously scans BLS Spain Algeria portal and secures openings within milliseconds of release. |
| 👥 | **Multi-Account System** | Manage multiple applicant profiles with credentials, visa category, and preferred VAC (Algiers / Oran) — import via CSV. |
| 🌐 | **Center & Category Support** | Full coverage for all BLS Algeria visa categories (Tourist, Business, Family Reunification, Study) and VAC locations. |
| 🛰️ | **Proxy Rotation** | Integrated residential and mobile proxy rotation per account to avoid IP blacklisting and rate limits. |
| 🤳 | **Selfie / Captcha Bypass** | Automatic handling of BLS facial verification, OTP prompts, and bot-detection checkpoints. |
| 🔔 | **Real-Time Notifications** | Instant alerts via Telegram & WhatsApp upon slot detection, booking confirmation, or OTP verification requirements. |
| 📊 | **Live Dashboard** | Real-time monitoring metrics: active scans, successful reservations, error rates, and account statuses. |
| 📜 | **Logs & Activity History** | Comprehensive audit logs per applicant account for full transparency and operational tracking. |
| 🔐 | **License Activation** | Hassle-free key-based activation with tier-based quota management embedded directly in Settings. |

<br/>

## 🖥️ Tech Stack

<div align="center">

<img src="https://img.shields.io/badge/Electron-2B2E3A?style=for-the-badge&logo=electron&logoColor=9FEAF9"/>
<img src="https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB"/>
<img src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white"/>
<img src="https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=node.js&logoColor=white"/>
<img src="https://img.shields.io/badge/SQLite-07405E?style=for-the-badge&logo=sqlite&logoColor=white"/>
<img src="https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white"/>
<img src="https://img.shields.io/badge/Telegram%20Bot%20API-2AABEE?style=for-the-badge&logo=telegram&logoColor=white"/>
<img src="https://img.shields.io/badge/electron--builder-47848F?style=for-the-badge&logo=electron&logoColor=white"/>

</div>

<br/>

## 🗺️ How It Works

```mermaid
flowchart LR
    A[Dashboard] --> B[Add / Import Algeria Accounts]
    B --> C{Select VAC Center}
    C -->|Algiers| D[BLS Algeria Engine]
    C -->|Oran| D[BLS Algeria Engine]
    D --> E[Slot Watcher — runs per account]
    E -->|No slot yet| E
    E -->|Slot found| F[Selfie / Captcha Bypass]
    F --> G[Auto-Fill & Submit Booking]
    G --> H{Result}
    H -->|Success| I((✅ Booking Success))
    H -->|Error| J[Retry + Proxy Rotation]
    I --> K((📨 Telegram Alert))
    I --> L((📱 WhatsApp Alert))
```

```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> Running: Run clicked
    Running --> SlotFound: BLS Algeria slot detected
    SlotFound --> CaptchaCheck: verification required
    CaptchaCheck --> Booking: solved automatically
    CaptchaCheck --> ManualNeeded: needs manual input
    Booking --> Success: confirmed
    Booking --> Error: rejected / timeout
    Error --> Running: auto-retry
    Success --> [*]
    ManualNeeded --> [*]
```

<br/>

## 📦 Download

<div align="center">

[![Download Latest Release](https://img.shields.io/badge/⬇%20DOWNLOAD%20LATEST%20BUILD-3F7FE0?style=for-the-badge&labelColor=0F2744)](https://onlineunknowns.github.io/AutoBooking/)

</div>

1. Go to the [**Download**](https://onlineunknowns.github.io/AutoBooking/#download) section.
2. Download the latest `SlotMiBot-Setup.exe` (Windows).
3. Follow the setup wizard or run directly.

<br/>

## 🚀 Getting Started

```text
1. Launch the app.
2. Go to "Accounts" → Add Account (or Import CSV for bulk accounts).
3. Select BLS Spain Algeria, choose your VAC (Algiers / Oran), and select the visa category.
4. Go to "Notifications" → paste your Telegram Bot Token + Chat ID → Save.
5. Hit "Run" on any account (or run several at once) and let the bot watch for you.
```

<details>
<summary><b>🔔 Setting up Telegram notifications</b></summary>
<br/>

1. Open Telegram and message **[@BotFather](https://t.me/BotFather)** → `/newbot` → copy the token it gives you.
2. Paste that token into **Notifications → Telegram Bot Token**.
3. Message your new bot once, then get your **Chat ID** (via [@userinfobot](https://t.me/userinfobot) or a group/channel ID).
4. Paste it into **Telegram Chat ID**, click **Send Test Alert** to confirm, then **Save**.

</details>

<br/>

## ⚠️ Disclaimer

This tool automates interactions with third-party appointment/visa provider websites. You are responsible for using it in accordance with the target provider's terms of service and any applicable local regulations. The developer is not responsible for accounts suspended, appointments lost, or any consequence resulting from misuse.

<br/>

## 📬 Connect

<div align="center">

<a href="https://wa.me/201200655872"><img src="https://img.shields.io/badge/WHATSAPP-25D366?style=for-the-badge&logo=whatsapp&logoColor=white"/></a>
<a href="https://t.me/SlotsScraps"><img src="https://img.shields.io/badge/TELEGRAM-2AABEE?style=for-the-badge&logo=telegram&logoColor=white"/></a>

</div>

<br/>

<div align="center">
<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:7C5CFF,100:0B0E14&height=120&section=footer"/>
<sub>Made with ⚙️ automation, ☕ patience, and a lot of retries.</sub>
</div>
