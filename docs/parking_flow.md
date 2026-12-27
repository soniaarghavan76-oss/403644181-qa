
# Parking Fee Flowchart

```mermaid
flowchart TD
    A([Start]) --> B{"hours <= 2?"}
    B -- Yes --> C["fee = 0"]
    B -- No --> D["fee = RATE * (hours - 2)"]
    D --> E{"fee > 5 * RATE?"}
    E -- Yes --> F["fee = 5 * RATE"]
    E -- No --> G["Return fee"]
    F --> G
    C --> G
    G --> H([End])
```
