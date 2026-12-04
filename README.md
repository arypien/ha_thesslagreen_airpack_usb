# AirPack Home – Home Assistant Integration

🇵🇱 *Polska wersja dokumentacji — w drugiej części pliku, poniżej.*

Integration for **Thesslagreen AirPack Home** heat recovery units (all h/v/f Energy/Energy+ models) via **Modbus RTU** (RS485 → USB).

## Key Features
- **Automatic USB Discovery:** The integration automatically detects your connected RS485 adapter.
- **Stable Connection:** Uses `/dev/serial/by-id/` paths automatically to ensure connectivity persists after reboots.
- **Full Control:** Supports Fan entity (speed 0-100%), operation modes (Auto/Manual/Boost), bypass control, and schedules.
- **Diagnostics:** Monitoring of all temperatures, airflow rates (CF), PWM voltages, and the full alarm list — the two global flags also name the active alarm codes.
- **Time Sync:** Automatically synchronizes the unit's clock with Home Assistant daily at 03:00.

## Requirements
- Home Assistant 2024.1.0+
- RS485 → USB Adapter (e.g., CH340, FTDI, CP210x)


## Installation

### HACS (recommended)

AirPack Home ships in the HACS default catalog, so no custom repository is needed:

1. Open HACS → Integrations.
2. Search for **AirPack Home** and install it.
3. Restart Home Assistant.

### Manual

Copy `custom_components/airpack_home` from the [release ZIP](https://github.com/arypien/ha_thesslagreen_airpack_usb/releases) into `config/custom_components/` and restart Home Assistant.

## Configuration
1. Settings → Devices & Services → **Add Integration** → search for "AirPack Home"
2. If an adapter is connected, it may be discovered automatically. Otherwise, select the port from the dropdown list.
3. Provide:
   - **Port**: Select from the list (recommended) or enter manually.
   - **Modbus Slave ID**: default is `10` (check unit label)
   - **Baudrate**: default is `9600`
   - **GWC**: select whether the installation has a ground heat exchanger. GWC entities and readings are only added when this option is enabled.
    
## Schedule card

For the weekly ventilation schedule, install the companion
**[AirPack – Ventilation Schedule Card](https://github.com/arypien/airpack-schedule-card)**
(HACS, category: **Lovelace**).

It provides a per-day, per-episode editor for:

 - start time,
 - ventilation intensity (0–100%),
 - supply temperature,
 - ventilation start time.
 
It also provides:

 - a Winter / Summer switch,
 - a Restore defaults button,
 - a PL/EN localised interface.

The card uses the integration's time.*, number.*, and select.* entities and automatically discovers them based on the device prefix, so no manual configuration is required.

**Full documentation & screenshots:**  
👉 [github.com/arypien/airpack-schedule-card](https://github.com/arypien/airpack-schedule-card)


## Wiring / Connection

<img width="520" height="475" alt="RJ45 pinout → USB-RS485 adapter wiring diagram" src="https://github.com/user-attachments/assets/84854d72-5b1c-4d5f-bea5-54d00eb4ae15" />
<img width="640" height="480" alt="AirPack Home connection panel — Modbus RTU on port 10" src="https://github.com/user-attachments/assets/326e586f-4bf8-4055-b61a-9fba84371fc7" />

The unit exposes Modbus RTU on the RJ45 socket labelled **10. AirMobile / Modbus RTU**.
A standard T568B cable is enough — only three wires are used:

| RJ45 pin | Signal | Adapter terminal |
|---|---|---|
| 1 (white-orange) | RS485 B(−) | B− |
| 2 (orange) | RS485 A(+) | A+ |
| 8 (brown) | GND | GND |
| 7 (white-brown) | +24 VDC out — **do not connect** | — |

The adapter is powered from USB, so the +24 V pin stays unconnected.

### Quick setup
1. Connect the **A/B** data lines of the RS485 → USB adapter to the corresponding terminals on the unit.
2. If the adapter is not detected, swap A and B (reversed polarity).

---

# AirPack Home – Integracja Home Assistant 🇵🇱

Integracja dla rekuperatorów **Thesslagreen AirPack Home** (wszystkie modele h/v/f Energy/Energy+) przez protokół **Modbus RTU** (RS485 → USB).

## Główne cechy
- **Automatyczne wykrywanie USB:** Integracja sama wykrywa podłączony adapter RS485.
- **Stabilne połączenie:** Automatycznie używa ścieżek `/dev/serial/by-id/`, dzięki czemu nie stracisz połączenia po restarcie serwera.
- **Pełna kontrola:** Obsługa wentylatora (Fan), trybów pracy (Auto/Manual/Boost), bypassu i harmonogramów.
- **Diagnostyka:** Odczyt wszystkich temperatur, przepływów (CF), napięć PWM i pełnej listy alarmów — dwie encje zbiorcze podają też nazwy aktywnych kodów.
- **Synchronizacja czasu:** Automatycznie synchronizuje zegar rekuperatora z czasem HA codziennie o 03:00.

## Wymagania
- Home Assistant 2024.1.0+
- Adapter RS485 → USB (np. CH340, FTDI, CP210x) podłączony do serwera HA


## Instalacja

### HACS (zalecane)

AirPack Home jest w domyślnym katalogu HACS, więc nie trzeba dodawać własnego repozytorium:

1. Otwórz HACS → Integracje.
2. Wyszukaj **AirPack Home** i zainstaluj.
3. Uruchom ponownie Home Assistant.

### Ręcznie

Skopiuj `custom_components/airpack_home` z [ZIP-a wydania](https://github.com/arypien/ha_thesslagreen_airpack_usb/releases) do `config/custom_components/` i uruchom ponownie Home Assistant.

## Konfiguracja
1. Ustawienia → Urządzenia i usługi → **Dodaj integrację** → szukaj „AirPack Home"
2. Jeśli masz podłączony adapter, integracja może zostać wykryta automatycznie. Jeśli nie, wybierz port z listy rozwijanej.
3. Podaj:
   - **Port**: Wybierz z listy (zalecane) lub wpisz ręcznie.
   - **Adres Modbus**: domyślnie `10` (patrz etykieta urządzenia)
   - **Baudrate**: domyślnie `9600`
   - **GWC**: wybierz, czy instalacja posiada gruntowy wymiennik ciepła. Encje i odczyty GWC są dodawane tylko po włączeniu tej opcji.
  
## Karta harmonogramu

Do tygodniowego harmonogramu wentylacji zainstaluj dodatkową
**[kartę AirPack – Ventilation Schedule](https://github.com/arypien/airpack-schedule-card)**
(HACS, kategoria: **Lovelace**).

Karta zapewnia edycję harmonogramu dla każdego dnia i każdego przedziału czasowego, w tym:

- godziny startu,
- intensywności wentylacji (0–100%),
- temperatury nawiewu,
- początku wietrzenia.

Dodatkowo dostępne są:

 - przełącznik Zima / Lato,
 - przycisk Przywróć domyślne,
 - interfejs w języku polskim i angielskim.

Wszystko działa w oparciu o encje time.*, number.* i select.* udostępniane przez tę integrację. Karta automatycznie wykrywa encje na podstawie prefiksu urządzenia, dzięki czemu nie wymaga ręcznej konfiguracji.

**Pełna dokumentacja i zrzuty ekranu:**  
👉 [github.com/arypien/airpack-schedule-card](https://github.com/arypien/airpack-schedule-card)

## Podłączenie

<img width="520" height="473" alt="Schemat podłączenia: pinout RJ45 → adapter USB-RS485" src="https://github.com/user-attachments/assets/dfe317eb-fd4d-4277-ae13-fb60b3523e48" />
<img width="640" height="480" alt="Panel przyłączeniowy AirPack Home — Modbus RTU na porcie 10" src="https://github.com/user-attachments/assets/3b0361cc-eba1-4b95-acc8-39a37c3616f5" />

Rekuperator udostępnia Modbus RTU na gniazdku RJ45 oznaczonym **10. AirMobile / Modbus RTU**.
Wystarczy standardowy kabel T568B — wykorzystywane są tylko trzy żyły:

| Pin RJ45 | Sygnał | Zacisk adaptera |
|---|---|---|
| 1 (biało-pomarańczowy) | RS485 B(−) | B− |
| 2 (pomarańczowy) | RS485 A(+) | A+ |
| 8 (brązowy) | GND | GND |
| 7 (biało-brązowy) | +24 VDC out — **nie podłączać** | — |

Adapter jest zasilany z USB, dlatego pin +24 V zostaje wolny.

### Szybkie podłączenie
1. Podłącz linie **A/B** adaptera RS485 → USB do odpowiednich zacisków urządzenia.
2. Gdy integracja nie wykrywa adaptera — zamień ze sobą A i B (odwrócona polaryzacja).

## Entities / Encje

### 🌍 GWC / Ground Heat Exchanger / Gruntowy Wymiennik Ciepła

If GWC is enabled during setup (or later in the integration options), the integration exposes the following GWC entities:

Jeśli GWC zostanie włączony podczas konfiguracji integracji (lub później w jej opcjach), integracja udostępnia następujące encje związane z GWC:

* **GWC status / Status GWC**
* **Regeneration type / Typ regeneracji**
* **GWC temperature / Temperatura GWC**

When GWC is disabled, no GWC-specific Modbus registers are read and no GWC entities are created.

Gdy GWC jest wyłączony, integracja nie odczytuje rejestrów Modbus związanych z GWC i nie tworzy żadnych encji GWC.

The integration also exposes the **summer and winter automatic schedules** as Home Assistant time entities: four time slots for each day of the week.

Integracja udostępnia również **automatyczne harmonogramy letnie i zimowe** jako encje typu `time` w Home Assistant: cztery przedziały czasowe dla każdego dnia tygodnia.

An unset schedule entry is reported as **unavailable**, because Home Assistant time entities cannot represent the AirPack disabled marker `0xA200`.

Niewprowadzony przedział czasowy jest oznaczany jako **niedostępny**, ponieważ encje typu `time` w Home Assistant nie mogą reprezentować znacznika wyłączenia AirPack `0xA200`.

### 🌬️ Fan / Wentylator

The main entity / Główna encja:

`fan.airpack_home`

It provides / Udostępnia:

* **On/Off / Włączanie i wyłączanie**
* **Speed 0–100% / Prędkość 0–100%**
* **Preset modes / Tryby pracy:**

  * **Auto / Automatyczny**
  * **Manual / Manualny**
  * **Boost / Wietrzenie**

### 🌡️ Temperatures / Temperatury

The integration exposes the following temperature and efficiency sensors:

Integracja udostępnia następujące sensory temperatury i sprawności:

* `outside_temperature` (TZ1) — **Outside temperature / Temperatura zewnętrzna**
* `supply_temperature` (TN1) — **Supply air temperature / Temperatura nawiewu**
* `exhaust_temperature` (TP) — **Exhaust air temperature / Temperatura wywiewu**
* `heat_recovery_efficiency` (%) — **Heat recovery efficiency / Sprawność odzysku ciepła**
* `fpx_temperature` (TZ2) — **FPX temperature / Temperatura FPX**
* `ambient_temperature` (TO) — **Ambient temperature / Temperatura otoczenia**

### 🚨 Alarms / Alarmy

All **S-type (blocking)** and **E-type (warning)** alarms are monitored as Home Assistant binary sensors.

Wszystkie alarmy typu **S (blokujące)** oraz **E (ostrzegawcze)** są monitorowane jako sensory binarne Home Assistant.

All alarm entities use the **Problem** device class.

Wszystkie encje alarmowe korzystają z klasy urządzenia **Problem**.

The two global flags (`Aktywne ostrzeżenie (E)` / `Aktywny błąd (S)`) carry extra attributes: `active_alarms` (which codes are on), `ambiguous_registers` (shared registers, where one flag covers several codes) and `raw_20C6` (the raw integer of such a register — a value above 1 proves the register is a bitfield).

Dwie encje zbiorcze (`Aktywne ostrzeżenie (E)` / `Aktywny błąd (S)`) mają dodatkowe atrybuty: `active_alarms` (które kody są aktywne), `ambiguous_registers` (rejestry wspólne, gdzie jedna flaga obejmuje kilka kodów) oraz `raw_20C6` (surowa wartość takiego rejestru — wartość większa od 1 dowodzi, że to bitfield).

Register 0x20C6 carries E196, E197, E198 and E199 behind a single bit, so a raised flag there is reported with every candidate code instead of one guessed name — a raised 0x20C6 never claims to be E196 alone.

Rejestr 0x20C6 obsługuje E196, E197, E198 i E199 jednym bitem, dlatego podniesiona flaga jest raportowana ze wszystkimi kodami-kandydatami, a nie jednym zgadywanym — flaga 0x20C6 nigdy nie jest podawana jako „E196".


## License / Licencja
MIT

---

## Credits

This integration was developed with the assistance of **MIX AI**.  
The AI generated the code based on the official Modbus RTU register documentation  
provided by Thesslagreen. Testing, validation and real-world verification  
was performed by the repository author.

---

## Podziękowania 🇵🇱

Integracja została napisana przy pomocy **MIX AI**.  
Kod powstał na podstawie oficjalnej dokumentacji rejestrów Modbus RTU  
dostarczonej przez Thesslagreen. Testowanie i weryfikacja na rzeczywistym  
urządzeniu zostały wykonane przez autora repozytorium.
