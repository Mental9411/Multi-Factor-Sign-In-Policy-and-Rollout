# Ordered decision flow

```mermaid
flowchart TD
 A[Sign-in event] --> B{Emergency account?}
 B -- Yes --> AL[ALLOW + alert]
 B -- No --> C{Service account?}
 C -- Yes --> D{Approved source and protocol?}
 D -- Yes --> AL2[ALLOW]
 D -- No --> BL2[BLOCK]
 C -- No --> E{Old protocol with active exception?}
 E -- No, old protocol --> BL3[BLOCK]
 E -- Yes / modern --> F{Non-India without matching travel?}
 F -- Yes --> BL4[BLOCK]
 F -- No --> G{10 failed tries in prior 10 min and unmanaged?}
 G -- Yes --> BL5[BLOCK]
 G -- No --> H{High-impact app?}
 H -- Yes --> I{Passkey or app factor?}
 I -- No --> BL6[BLOCK]
 I -- Yes and managed --> AL6[ALLOW]
 I -- Yes and unmanaged --> ASK6[ASK]
 H -- No --> J{Method}
 J -- Passkey / app --> AL7[ALLOW]
 J -- SMS + managed --> AL8[ALLOW]
 J -- SMS + unmanaged --> ASK7[ASK]
 J -- Password only --> ASK8[ASK]
```
