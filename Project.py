digit_place_translations = {100:"жүз",1000:"миң",1000000:"миллион"}
# Will be abbreviated as "dpt"

ones_translations = {0:"нөл", 1:"бир", 2:"эки", 3:"үч", 4:"төрт", 5:"беш", 6:"алты", 7:"жети", 8:"сегиз", 9:"тогуз"}

# Will be abbreviated as "ot"

tens_translations = {1:"он", 2:"жыйырма", 3:"отуз", 4:"кырк", 5:"элүү", 6:"алтымыш", 7:"жетимиш", 8:"сексен", 9:"токсон"}

# Will be abbreviated as "ot"

number = int(input())

# Returns number, if it's equal to zero or million, because these numbers outside the main rule
def exceptional_nums (n,dpt, ot):
    if n == 0:
        print(ot[0])
    if n == 1000000:
        print(dpt[1000000])
    else:
        return False

# To avoid errors, integrated the condition do not allow remaining code to work.
if exceptional_nums(number, digit_place_translations, ones_translations) is False:
    # Divides the initial number in numbers for easy translation, according the kyrgyz grammar, and save them into additional dictionary
    def grammatical_dict(n):
        thousands = n // 1000
        gr_dict = {}
        gr_dict["hun_of_th"] = thousands // 100
        gr_dict["tens_of_th"] = (thousands % 100) // 10
        gr_dict["ones_of_th"] = (thousands % 100) % 10
        gr_dict["hundreds"] = (n - thousands * 1000) // 100
        gr_dict["tens"] = (n - thousands * 1000 - gr_dict["hundreds"] * 100) // 10
        gr_dict["ones"] = (n - thousands * 1000 - gr_dict["hundreds"] * 100) % 10
        return gr_dict

    # Writes the thousands of initial number in Kyrgyz
    def kyrgyz_numbers_th(n,dpt,tt,ot):
        gr_dict = grammatical_dict(number)
        res = ""
        if gr_dict["hun_of_th"] == 1:
            res += dpt[100]
        if gr_dict["hun_of_th"] > 1:
            res += f"{ot[gr_dict["hun_of_th"]]} {dpt[100]}"
        if gr_dict["tens_of_th"] > 0:
            res += f" {tt[gr_dict["tens_of_th"]]}"
        if gr_dict["ones_of_th"] > 0:
            res += f" {ot[gr_dict["ones_of_th"]]}"
        if res != "":
            res += f" {dpt[1000]} "
        return res

    # Writes the remaining of initial number after written thousands. (In Kyrgyz)
    def kyrgyz_numbers_remain(n, dpt, tt, ot):
        gr_dict = grammatical_dict(number)
        res = ""
        if gr_dict["hundreds"] == 1:
            res += f"{dpt[100]}"
        if gr_dict["hundreds"] > 1:
            res += f"{ot[gr_dict["hundreds"]]} {dpt[100]}"
        if gr_dict["tens"] > 0:
            res += f" {tt[gr_dict["tens"]]}"
        if gr_dict["ones"] > 0:
            res += f" {ot[gr_dict["ones"]]}"
        return res

    # General Output. It deletes unnecessary spaces from the left and right
    def kyrgyz_output(thousands,remaining):
        result = thousands + remaining
        return result.strip()


    print(kyrgyz_output(kyrgyz_numbers_th(number, digit_place_translations, tens_translations, ones_translations),
                        kyrgyz_numbers_remain(number, digit_place_translations, tens_translations, ones_translations)))


#Call the function if number is 0 or 1000000
# print(nums_to_kyrgyz_text(number, digit_place_translations, ones_translations, tens_translations))