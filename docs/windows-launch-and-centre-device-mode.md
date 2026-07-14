# Windows launch and centre-device mode

Status: planning only  
Issue: HALO-17  
Last reviewed: 15 July 2026

## Decision summary

Halo can become the first operational screen a centre leader sees, but a website cannot make Windows launch it or reliably take focus after unlock. That behaviour must be configured on each device, enforced by centre IT/device policy, or supplied later by a desktop application.

For an early pilot, use a normal Edge shortcut in the current user's Windows Startup folder. If a centre needs a delay, retry, or a second launch after workstation unlock, use a Scheduled Task configured by an administrator or IT instead. Both options should open Halo in a normal, closable browser window and should be enabled with the centre/user's agreement.

Do not make kiosk mode, Assigned Access, Shell Launcher, a PWA, or a desktop wrapper part of the current prototype. These are separate deployment or future-product decisions.

## What the web application can and cannot control

Halo as a browser-based SaaS can:

- provide a stable HTTPS URL that a shortcut, browser, task, or device policy can open;
- remember an authenticated session where the future authentication and centre policy allow it;
- provide a useful default landing screen once the page has loaded;
- detect ordinary in-page visibility and focus changes while the page is alive, for example to refresh stale data after it becomes visible; and
- be made installable as a PWA in later work, if that app-like experience is valuable.

Halo as a browser-based SaaS cannot:

- start Windows, sign a user in, or launch itself before an interactive user session exists;
- register itself for Windows startup without an explicit installation, user action, administrator action, or managed policy;
- bypass the Windows lock screen or know that a locked device has been legitimately unlocked;
- reliably move its window in front of another application; Windows deliberately restricts applications from stealing foreground focus;
- guarantee that a browser window remains open, full-screen, signed in, online, or on the intended monitor; or
- turn a shared admin PC into a secure kiosk through JavaScript or a product setting.

This distinction is important: Halo can make its first page excellent, but Windows or a desktop host decides whether and how that page appears.

## Options compared

| Approach | What it does | Best fit | Permissions/support | Unlock and foreground behaviour | Main trade-offs |
| --- | --- | --- | --- | --- | --- |
| Startup shortcut | Places a shortcut to Halo or to `msedge.exe <Halo URL>` in the signed-in user's Startup folder. Windows opens it after that user signs in. | Pilot, demo, one or a few centre admin PCs | Usually no admin rights for the current user's folder; explicit user/centre consent. An all-users shortcut normally needs admin/IT access. | Does not run at machine boot before sign-in. Does not relaunch after unlock and does not guarantee focus if the user is already working. | Simplest, visible, easy to remove. It can open duplicates and depends on the browser/profile/default-browser state. |
| Scheduled Task | Starts Edge with Halo at user logon, optionally after a delay. A separate session-unlock trigger can attempt to open it again. | Managed pilot or centre admin PC where startup timing/retry matters | Task creation may be possible per user, but administrator/IT ownership is recommended. Running for all users, with elevated rights, or deploying centrally requires IT/admin policy. | A logon task is dependable for launch. An unlock task can launch/navigate, but Windows may deny focus and repeated unlocks can create duplicate tabs/windows. Use “do not start a new instance” and test browser behaviour. | More controllable but more support burden and easier to misconfigure. A task that runs at system startup cannot display a normal window until an interactive session exists. |
| Edge-installed site/PWA with auto-start | Installs Halo into Edge as an app-like window. Edge offers an **Auto-start on device login** choice; managed Edge policy can control installed web apps and OS-login behaviour. | Later polished admin-PC deployment, after deciding that PWA installation is worth supporting | User installation and consent for an unmanaged device; Edge management policy and IT for forced/standardised deployment. Halo would need later PWA validation and likely manifest work. | Starts at sign-in, not unlock. Still subject to Windows focus rules. It can be closed unless stronger device policy is used. | Cleaner app window, Start/taskbar presence, and easy return. Browser/profile/version dependencies remain; installation is not a security boundary. |
| Managed normal browser | IT configures Edge or Chrome startup URLs and browser policy, while leaving the PC as a normal workstation. | Fleet deployment to ordinary centre admin PCs | Managed browser, Group Policy, Intune/MDM, or equivalent IT tooling. | Opens Halo when the managed browser starts; OS startup still needs a startup mechanism. No reliable focus takeover after unlock. | Central and supportable without locking down the device, but policies may conflict with other organisational browser requirements. |
| Edge kiosk command line | Starts Edge in full-screen digital-signage mode or limited public-browsing mode at a fixed URL. | Trial on a dedicated reception/display device; foundation for a managed kiosk | A shortcut can demonstrate it, but a real deployment needs IT ownership, a restricted account, exit/service procedures, and browser policy. | If Edge remains the kiosk session, Halo is visible again after unlock. Edge alone does not automatically restart after it is closed; Assigned Access or Shell Launcher supplies stronger recovery. | Strong visual presence but changes normal navigation. Edge kiosk uses InPrivate sessions, so authentication/session retention must be tested. Open/save dialogs and allowed URLs need policy review. |
| Chrome on Windows with command-line/full-screen settings | Can open a fixed site in a stripped-down/full-screen browser session; managed Chrome can enforce startup URLs and install web apps. | Only when a centre is standardised on managed Chrome and IT owns the setup | Local configuration for a demonstration; Chrome Enterprise/Windows policy for a supportable fleet. | Same Windows focus limits. A browser window alone is not a locked-down Windows kiosk or a restart supervisor. | Google documents locked-down Chrome kiosk management primarily for ChromeOS. For Windows centre kiosks, prefer the documented Edge + Windows Assigned Access path unless IT has an established Chrome design. |
| Windows Assigned Access | Applies a single-app kiosk or restricted multi-app experience to a standard kiosk account. Microsoft Edge is a supported kiosk app. | Dedicated reception, wall display, or single-purpose admin screen | Administrator/IT configuration. Supported Windows edition and build, UAC, console sign-in, kiosk account, policy/MDM/provisioning, and a tested escape/service path are required. | The kiosk app is the user experience after kiosk-account sign-in, so it naturally returns after lock/unlock. It is not intended to foreground Halo over work in a normal director account. | Appropriate security boundary for a dedicated device. Restricts other work, affects sign-in/auth design, and needs device lifecycle support. Assigned Access is available on Windows Pro, Enterprise, Education, and IoT Enterprise. |
| Shell Launcher / dedicated centre-device mode | Replaces Windows Explorer for a selected account with a designated shell and can take action when that shell exits. | Highly controlled, single-purpose centre hardware where Assigned Access is insufficient | Significant IT/MDM/image engineering. Shell Launcher is an optional feature supported on Enterprise, Education, and IoT Enterprise editions, not ordinary Pro. Use a least-privilege service account. | The chosen shell owns the signed-in session, giving the strongest “always returns” behaviour. It still must not bypass lock/sign-in policy. | Highest operational and recovery risk. Browser process hand-off, updates, networking, servicing, emergency exit, and monitoring all need design. Excessive for a pilot or shared admin PC. |
| Electron or Tauri desktop wrapper | Packages Halo in a native desktop host that could register an approved run-at-login entry, manage one app window, and integrate with Windows lifecycle APIs. | Later production software, only if deployment/control needs justify native ownership | New signed application, installer/update channel, code-signing, security review, IT allow-listing, and explicit startup consent or managed policy. | Can react more deliberately to session events, but even native apps are restricted from stealing focus. It should show a notification/taskbar affordance or use managed kiosk policy rather than fight the user. | Adds release, patching, attack-surface, compatibility, and support costs. Tauri is generally smaller; Electron has a broader mature ecosystem. A wrapper is not required merely to open a URL at logon. |

## Recommended paths by use case

### Early pilot or demo

Use a per-user Startup folder shortcut that opens the production/pilot Halo URL in Edge. Keep the browser window normal and closable. Pin the same shortcut or installed site to the taskbar so a leader can return to Halo deliberately.

Pilot checklist:

1. Confirm the named centre leader and the device owner agree to auto-open Halo.
2. Use the leader's existing Windows account and managed browser profile; do not introduce automatic Windows sign-in.
3. Put a clearly named **Halo** shortcut in `shell:startup` for that user. Prefer an explicit Edge shortcut if consistent browser behaviour matters; use a URL shortcut if respecting the centre's default browser matters more.
4. If network/login startup races are observed, replace the shortcut with a logon Scheduled Task with a short delay. Do not add an unlock trigger unless the pilot demonstrates a real need.
5. Pin Halo to the taskbar and teach the user the ordinary return path. The dependable fallback is user control, not forced focus.
6. Record Windows edition/build, browser/version and management status, account type, multiple-monitor setup, authentication behaviour, and any centre software that starts at the same time.
7. Provide a one-step rollback: remove the Startup shortcut or disable the task.

This approach is low risk, reversible, and sufficient to test whether “first screen in the morning” improves the operating routine. It is not a kiosk and should not be represented as one.

### Centre admin PC deployment

For a shared-purpose work PC, keep Windows Explorer and normal user control. Start with the pilot approach. If more than a small number of machines are involved, publish an IT-owned deployment guide and use the centre's existing management tooling to deploy:

- an Edge-installed site/PWA or managed browser shortcut;
- a user-logon startup entry;
- the approved Halo origin and authentication/browser settings; and
- a pinned Start/taskbar entry for intentional return.

Do not launch Halo on every unlock by default. Unlocking a shared-purpose PC often means the user intends to resume another sensitive task. If a centre explicitly requests the behaviour, test a session-unlock Scheduled Task with duplicate suppression and accept that Windows may leave it behind the current app.

### Dedicated kiosk, reception, or admin screen

Use a separate least-privilege Windows account and Edge kiosk under Assigned Access. Choose digital signage only for a non-navigational display; choose public browsing or a restricted multi-app configuration when staff need browser controls, authentication, printing, downloads, accessibility tools, or another approved app.

Do not convert a director's ordinary account or multipurpose PC into a kiosk. Define who can exit and service the kiosk, how the device receives Windows/Edge updates, what happens when Halo or the network is unavailable, and how unattended personal information is protected.

Use Shell Launcher only when a documented requirement cannot be met by Assigned Access—for example, a future native shell with a defined restart contract on Enterprise-class dedicated hardware.

### Later production software

A web deployment remains the default recommendation. Consider a PWA first if centres want an app-like window, taskbar identity, and managed auto-start while retaining the browser security/update model.

Open a separate desktop-wrapper discovery/build issue only if validated requirements need capabilities the managed web/PWA path cannot supply, such as robust native session lifecycle integration, device peripherals, offline operation, or an application-level updater. A wrapper must still respect Windows focus rules and should expose an opt-in run-at-login setting unless IT policy owns the device.

## Unlock and foreground policy

“Return after unlock” has two different meanings and should not be conflated:

- **Dedicated device:** Halo is the only or primary allowed app, so it remains visible when the kiosk session is unlocked. Assigned Access or a dedicated-device design is appropriate.
- **Multipurpose PC:** Halo attempts to cover whatever the person was doing before lock. This is disruptive, can expose centre information, and conflicts with Windows' protection against focus stealing. The default should be a pinned Halo entry, not forced foreground.

Windows explicitly limits which desktop processes may activate a foreground window and may flash the taskbar instead. A Scheduled Task, PWA, Electron app, or Tauri app does not remove that rule. Any later native design should treat a notification, taskbar highlight, or user click as the safe fallback.

## Privacy, safety, and compatibility risks

- **Information exposure:** An automatically opened operational dashboard could expose child, family, staffing, incident, financial, or contact data to visitors and unauthorised staff. Halo needs a safe signed-out/locked state, role-based content, appropriate session expiry, and privacy review before unattended display.
- **User autonomy:** Repeatedly reclaiming focus interrupts calls, payroll, enrolment, incident reporting, or assistive workflows. Startup must be easy to disable on a normal workstation and must have named user/device-owner consent.
- **Shared identity:** Auto-start is not auto-authentication. Never store a shared password in a shortcut, task argument, URL, script, or kiosk configuration. Decide whether each staff member signs in or a tightly restricted device identity is appropriate.
- **Kiosk authentication:** Edge kiosk sessions are InPrivate, which intentionally avoids retaining normal browsing data. Halo sign-in, MFA, conditional access, session timeout, downloads, printing, camera, and pop-up/redirect origins must be tested in the chosen kiosk mode.
- **Startup races and duplicates:** Network, VPN, browser update, profile prompts, default-browser prompts, and other startup apps can delay or obscure Halo. Unlock triggers can create multiple tabs. Add a delay and instance suppression only after observing the problem.
- **Availability:** A dedicated screen needs an offline/error state, reconnection behaviour, remote health signal, and a documented manual recovery route. A white browser error page is not an operational fallback.
- **Compatibility:** Inventory Windows edition/build and patching, Edge/Chrome version and management, CPU architecture, account/domain type, security software, proxy/VPN/certificates, display topology, accessibility needs, sleep/lock policy, and existing startup policies before standardising a method.
- **Device security:** Do not disable the lock screen, UAC, endpoint protection, or Windows updates to make Halo feel persistent. Do not enable automatic Windows sign-in on a normal centre PC.
- **Support ownership:** Every forced configuration needs a named owner, removal procedure, recovery/admin account, change log, and a way to service the device without exposing kiosk escape mechanisms to ordinary users.

## Prerequisites for later implementation

Before creating a deployment/build ticket, capture:

1. **Scenario and owner:** pilot admin PC, managed admin fleet, or dedicated kiosk; centre owner and IT/support owner.
2. **Device inventory:** Windows editions/builds, browser standard, device management method, account/domain model, monitors, sleep/lock rules, network dependencies, and security tooling.
3. **Experience contract:** exact event (user logon, browser start, or kiosk-account sign-in), target URL/route, window/full-screen choice, monitor, allowed exit path, retry behaviour, and whether duplicates are prohibited.
4. **Authentication and privacy:** user/device identity, MFA and conditional access, least privilege, session lifetime, safe signed-out state, unattended-screen rules, audit expectations, and approved origins.
5. **Operational design:** updates, monitoring, offline/error screen, network recovery, remote support, break-glass servicing, rollback, and device replacement.
6. **Security review:** browser/Windows policy, allow-lists, downloads/printing/clipboard, links and pop-ups, URL parameters, certificate/proxy requirements, physical access, and kiosk escape testing.
7. **Compatibility test matrix:** supported Windows and browser versions plus the centre's real management/security stack and assistive technology.
8. **Pilot success measures:** morning visibility, time to reach Halo, disable/close rate, duplicate launches, sign-in failures, staff interruption, support incidents, and privacy/security findings.
9. **Rollout assets:** approved shortcut/task or policy package, versioned deployment guide, user notice/consent, help-desk runbook, rollback steps, and acceptance sign-off.

No credentials, tokens, user identifiers, centre identifiers, or environment secrets should be embedded in a URL, shortcut, Scheduled Task, command line, or policy file.

## Issue and documentation recommendation

- Keep **HALO-17** as completed research/planning. It is not a current demo blocker and should not become application code.
- Create a **deployment guide task** when a named pilot centre and its Windows/browser inventory are known. That task should produce and test the reversible Startup shortcut first, with Scheduled Task instructions as a conditional fallback.
- Create a separate **kiosk deployment issue** only for a validated dedicated-device use case. It should cover Assigned Access, account/authentication/privacy design, operations, recovery, and real hardware testing.
- Create a **future build/discovery issue** for PWA or desktop packaging only when evidence shows the deployment guide cannot meet the need. Do not add a Halo product setting that claims to control Windows startup or foreground focus; those controls belong to the browser, OS, installer, or device policy.

## Reference material

Primary platform guidance used for this decision:

- Microsoft: [Startup apps and user control](https://learn.microsoft.com/en-us/windows/win32/w8cookbook/startup-apps)
- Microsoft: [Task Scheduler trigger types](https://learn.microsoft.com/en-us/windows/win32/taskschd/trigger-types)
- Microsoft: [Windows foreground-window restrictions](https://learn.microsoft.com/en-us/windows/win32/api/winuser/nf-winuser-setforegroundwindow)
- Microsoft: [Use PWAs in Edge, including auto-start on device login](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/ux)
- Microsoft: [Edge web-app management policy](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-browser-policies/webappsettings)
- Microsoft: [Configure Edge kiosk mode](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-configure-kiosk-mode)
- Microsoft: [Assigned Access overview and requirements](https://learn.microsoft.com/en-us/windows/configuration/assigned-access/)
- Microsoft: [Assigned Access recommendations](https://learn.microsoft.com/en-us/windows/configuration/assigned-access/recommendations)
- Microsoft: [Shell Launcher overview and edition requirements](https://learn.microsoft.com/en-us/windows/configuration/shell-launcher/)
- Google: [Manage Chrome policies on Windows PCs](https://support.google.com/chrome/a/answer/187202)
- Google: [Chrome startup URL policy](https://chromeenterprise.google/policies/#RestoreOnStartupURLs)

Platform details and support matrices change. Recheck these sources against the target device versions when a deployment guide is created.
