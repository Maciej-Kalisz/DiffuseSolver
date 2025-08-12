def conv(s: str) -> str:
    return chr(int(s, 16))

while True:
    print(
    """Choices:
    1    wires   | 2   button   | 3        hex     | 4       tiles    | 5   keypad
    6   binary   | 7    maths   | 8    colours     | 9       multi    | 10  timing
    11   morse   | 12    echo   | 13  counting     | 14  interview    | 15    exit
    """)
    choice = int(input("Select a mode to play: "))

    match choice:
        case 1: # wires
            wires = input("Enter sequence of wires: ")

            if len(wires) == 3:
                if not wires.__contains__('r'):
                    print("Cut first")
                elif wires.__contains__('w'):
                    print("Cut second")
                else:
                    print("Cut third")

            elif len(wires) == 4:
                if not wires.__contains__('g'):
                    print("Cut first")
                elif not wires.__contains__('b'):
                    print("Cut second")
                elif not wires.__contains__('w'):
                    print("Cut third")
                else:
                    print("Cut fourth")

            else:
                light = input("Enter the light colour: ")

                match light:
                    case "red":
                        print("Cut first")

                    case "green":
                        print("Cut second")

                    case "blue":
                        print("Cut third")

                    case "yellow":
                        print("Cut fourth")

                    case _:
                        print("Cut last")

        case 2: # button
            clicks = 0

            # TODO: button logic

            if clicks < 3:
                print("down")
            else:
                print("up")

        case 3: # hex
            chars = input("Enter sequence of characters: ").split(" ")

            res = ""

            for char in chars:
                res += conv(char)

            print(res)

        case 4: # tiles
            c = input("Enter the tiles in order: ")
            count = 0

            for col in c:
                match col:
                    case "r":
                        count += 1
                    case "g":
                        count += 9
                    case "b":
                        count += 7
                    case "y":
                        count += 2
                    case "p":
                        count += 6
                    case "w":
                        count += 5
                    case _:
                        pass
            print(count)

        case 5: # keypad
            x = 0
            y = 0

            digits_str = input("Enter the sequence of digits: ").split(" ")
            digits = []

            for digit in digits_str:
                digits.append(int(digit))

            y /= 2

            if digits[0] < 10:
                x = 15
            elif 10 <= digits[0] < 20:
                x = 20
            elif 20 <= digits[0] < 80:
                x = 30
            else:
                x = 10

            if digits[1] < 10:
                x += 10
            elif 10 <= digits[1] < 20:
                x *= 2
            elif 20 <= digits[1] < 80:
                x *= 3
            else:
                x -= 10

            if digits[2] < 10:
                x *= 2
            elif 10 <= digits[2] < 20:
                x *= 3
            elif 20 <= digits[2] < 80:
                x -= 5
            else:
                pass

            if digits[3] < 10:
                x *= 2
            elif 10 <= digits[3] < 20:
                x += 20
            elif 20 <= digits[3] < 80:
                x += 50
            else:
                x *= 3

            z = x - y

            if z <= 0:
                print(f"{digits[0]}, {digits[1]}, {digits[2]}, {digits[3]}")
            elif z <= 19.5:
                print(f"{digits[0]}, {digits[1]}, {digits[3]}, {digits[2]}")
            elif z <= 49.5:
                print(f"{digits[3]}, {digits[2]}, {digits[1]}, {digits[0]}")
            elif z <= 89.5:
                print(f"{digits[1]}, {digits[3]}, {digits[0]}, {digits[2]}")
            else:
                print(f"{digits[2]}, {digits[0]}, {digits[1]}, {digits[3]}")

        case 6: # binary
            pass

        case 7: # maths
            pass

        case 8: # colours
            pass

        case 9: # multi
            pass

        case 10: # timing
            s = input("Enter the values: ").split(" ")
            x = sum(list(map(int, s[0])))

            y = sum(list(map(int, (s[1].replace("A", "4")
                       .replace("B", "3")
                       .replace("C", "7")
                       .replace("D", "9")))))

            z = x * y

            if z < 60:
                print("white")
            elif z < 100:
                print("red")
            elif z < 200:
                print("yellow")
            elif z < 300:
                print("green")
            elif z < 400:
                print("blue")
            elif z < 500:
                print("yellow")
            elif z < 600:
                print("red")
            else:
                print("white")

        case 11: # morse
            pass

        case 12: # echo
            print("copy the number")

        case 13: # counting
            print("if rectangle above timer is lit, count lit boxes, otherwise count unlit")

        case 14: # interview
            print("answer the question")

        case 15: # exit
            print("booshhh")
            break

        case _:
            print("booshhh")
            break
