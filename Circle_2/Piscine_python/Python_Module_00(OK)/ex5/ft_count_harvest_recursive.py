def ft_count_harvest_recursive():
    days_left = int(input("Days until harvest: "))

    def count_days(i):
        if i > days_left:
            print("Harvest time!")
            return
        print(f"Day {i}")
        count_days(i + 1)
    count_days(1)
