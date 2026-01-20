def ft_count_harvest_recursive(days: int = -1, current_days: int = -2) -> None:
    if days == -1:
        days = int(input("Days until harvest: "))
        current_days = 1
    if current_days > days:
        print("Harvest time!")
        return
    print("Day " + str(current_days))
    ft_count_harvest_recursive(days, current_days + 1)
