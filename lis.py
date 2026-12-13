def find_lis(numbers):
    n = len(numbers)

    dp = [1] * n
    prev = [-1] * n

    for i in range(n):
        for j in range(i):
            if numbers[j] < numbers[i]:
                if dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
                    prev[i] = j

    max_index = dp.index(max(dp))
    lis_length = dp[max_index]

    lis = []
    current = max_index

    while current != -1:
        lis.append(numbers[current])
        current = prev[current]

    lis.reverse()

    return lis_length, lis, dp, prev


def display_dp_table(numbers, dp, prev):
    index_width = max(len("Index"), len(str(len(numbers) - 1)))
    number_width = max(
        len("Number"),
        max(len(str(num)) for num in numbers)
    )
    dp_width = max(
        len("DP Value"),
        max(len(str(value)) for value in dp)
    )
    previous_width = max(
        len("Previous (index)"),
        max(len(str(index)) if index != -1 else 1 for index in prev)
    )

    print("\n[DP Table]")
    print(
        f"{'Index':<{index_width}}  "
        f"{'Number':<{number_width}}  "
        f"{'DP Value':<{dp_width}}  "
        f"{'Previous (index)':<{previous_width}}"
    )

    table_width = (
        index_width + number_width + dp_width + previous_width + 6
    )
    print("-" * table_width)

    for i in range(len(numbers)):
        previous = prev[i] if prev[i] != -1 else "-"

        print(
            f"{i:<{index_width}}  "
            f"{numbers[i]:<{number_width}}  "
            f"{dp[i]:<{dp_width}}  "
            f"{previous:<{previous_width}}"
        )


def main():
    try:
        user_input = input(
            "Masukkan angka (pisahkan dengan spasi): "
        )

        numbers = list(map(int, user_input.split()))

        if not numbers:
            print("Error: Input tidak boleh kosong.")
            return

        length, subsequence, dp, prev = find_lis(numbers)

        display_dp_table(numbers, dp, prev)

        print("\n[Hasil]")
        print("Input:", numbers)
        print("Panjang LIS:", length)
        print("Subsequence:", subsequence)

    except ValueError:
        print("Error: Masukkan bilangan bulat yang valid!")


if __name__ == "__main__":
    main()
