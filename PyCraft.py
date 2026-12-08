def get_float(prompt: str, allow_negative: bool = True) -> float:
    while True:
        try:
            val = float(input(prompt))
            if not allow_negative and val < 0:
                print("Error: Value cannot be negative.")
                continue
            return val
        except ValueError:
            print("Error: Please enter a valid number.")


def get_positive_int(prompt: str) -> int:
    while True:
        try:
            val = int(input(prompt))
            if val <= 0:
                print("Error: Please enter a number greater than 0.")
                continue
            return val
        except ValueError:
            print("Error: Please enter a valid whole number.")


def classify_temperature(temp: float) -> str:
    # Thresholds in Celsius: Cold < 20, Moderate 20 - 32, Hot > 32
    if temp < 20.0:
        return "Cold"
    elif temp <= 32.0:
        return "Moderate"
    else:
        return "Hot"


def renumber_days(records: list[dict]) -> None:
    for idx, record in enumerate(records, start=1):
        record["day"] = idx


def enter_observations(existing_count: int = 0, use_sample: bool = False) -> list[dict]:
    records = []

    if use_sample:
        sample_data = [
            (18.5, 0.0),
            (24.0, 4.5),
            (34.2, 0.0),
            (29.8, 12.0),
            (21.0, 2.0),
        ]
        for offset, (temp, rain) in enumerate(sample_data, start=1):
            records.append(
                {
                    "day": existing_count + offset,
                    "temp": temp,
                    "rain": rain,
                }
            )
        print(f"\n[Loaded {len(sample_data)} sample days of weather data]")
        return records

    num_days = get_positive_int("Enter number of days to record: ")
    for offset in range(1, num_days + 1):
        day_num = existing_count + offset
        print(f"\n--- Day {day_num} ---")
        temp = get_float("Enter temperature (°C): ", allow_negative=True)
        rain = get_float("Enter rainfall (mm): ", allow_negative=False)
        records.append({"day": day_num, "temp": temp, "rain": rain})

    return records


def show_observations(records: list[dict]) -> None:
    if not records:
        print("No weather observations recorded yet.")
        return

    print("\nDay | Temp (°C) | Rainfall (mm) | Category")
    print("-" * 46)
    for r in records:
        category = classify_temperature(r["temp"])
        print(f"{r['day']:<3} | {r['temp']:>9.1f} | {r['rain']:>13.1f} | {category}")


def show_summary(records: list[dict], rain_threshold: float = 5.0) -> None:
    if not records:
        print("No weather data available for summary.")
        return

    temps = [r["temp"] for r in records]
    rains = [r["rain"] for r in records]

    avg_temp = sum(temps) / len(temps)
    max_temp = max(temps)
    min_temp = min(temps)

    max_temp_days = [str(r["day"]) for r in records if r["temp"] == max_temp]
    min_temp_days = [str(r["day"]) for r in records if r["temp"] == min_temp]

    total_rain = sum(rains)
    avg_rain = total_rain / len(rains)
    max_rain = max(rains)
    highest_rain_days = [str(r["day"]) for r in records if r["rain"] == max_rain]

    above_threshold_days = sum(1 for r in records if r["rain"] > rain_threshold)

    print("\n" + "=" * 52)
    print("            WEATHER OBSERVATIONS SUMMARY")
    print("=" * 52)
    print(f"Total Days Recorded     : {len(records)}")
    print(f"Average Temperature     : {avg_temp:.2f} °C")
    print(f"Highest Temperature     : {max_temp:.1f} °C (Day(s): {', '.join(max_temp_days)})")
    print(f"Lowest Temperature      : {min_temp:.1f} °C (Day(s): {', '.join(min_temp_days)})")
    print(f"Total Rainfall          : {total_rain:.1f} mm")
    print(f"Average Rainfall        : {avg_rain:.2f} mm")
    print(f"Highest Rainfall        : {max_rain:.1f} mm (Day(s): {', '.join(highest_rain_days)})")
    print(f"Days w/ Rain > {rain_threshold:.1f}mm  : {above_threshold_days}")
    print("-" * 52)
    print("Day-by-Day Temperature Comparison:")
    for r in records:
        diff = r["temp"] - avg_temp
        sign = "+" if diff >= 0 else ""
        print(
            f"  Day {r['day']}: {r['temp']:.1f} °C ({classify_temperature(r['temp'])}, "
            f"{sign}{diff:.1f} °C vs avg)"
        )
    print("=" * 52)


def main() -> None:
    records = []
    rain_threshold = 5.0

    while True:
        print("\n--- Weather Data Analyzer ---")
        print("1. Add daily weather observations")
        print("2. Load sample weather data (replaces current data)")
        print("3. View all observations")
        print("4. View weather summary & comparison")
        print("5. Clear all observations")
        print("6. Exit")
        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            records.extend(enter_observations(existing_count=len(records), use_sample=False))
        elif choice == "2":
            records = enter_observations(existing_count=0, use_sample=True)
        elif choice == "3":
            show_observations(records)
        elif choice == "4":
            show_summary(records, rain_threshold=rain_threshold)
        elif choice == "5":
            records.clear()
            print("All weather observations cleared.")
        elif choice == "6":
            print("Exiting Weather Data Analyzer.")
            break
        else:
            print("Error: Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
