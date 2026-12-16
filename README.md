# Project title: Number to text

## Prepared by: Kurmanbekov Kanat | SISE


### Drive
My [drive](https://drive.google.com/drive/folders/1A9OItxRt794RQxrxD7bFinNpkGU_LyaW?usp=sharing)
### Presentation

My presentation is [here](https://drive.google.com/file/d/14lpSvImBWbFLjU0jz3deqdXSJBzuupPV/view?usp=sharing).

### Video 


My video is [here.]([here](https://docs.google.com/presentation/d/1WiToHmW5i9hKP16eDwO22tPXVsLFvpdCO9_CicaxDXM/edit?usp=sharing).)

### Content

- [Description](#description)
- [Challenges](#challenges)
- [Algorithms and DS](#algorithms-and-data-structure)
- [Screenshots and Test](#screenshots-project)
- [Conclusion](#conclusion)


### Description

#### This project is Number to Text Converter. The converter does the following tasks:

1. Gets users input (As an integer). For example: 19856
2. Converts it to the kyrgyz text
3. Gives appropriate and clear output. For example: он тогуз мин сегиз жүз эллү алты

### Challenges

* To understand how to connect kyrgyz grammar with given number;

* To build correct data structure. Make it easy to read;
```
#(Using commentaries for expalnation)

digit_place_translations = {100:"жүз",1000:"миң",1000000:"миллион"}
# Will be abbreviated as "dpt"
```
* First time I faced the call of function inside the other functions;

```
#(Inside the function call, another function call):

print(kyrgyz_output(kyrgyz_numbers_th(number, digit_place_translations, tens_translations, ones_translations),
      kyrgyz_numbers_remain(number, digit_place_translations, tens_translations, ones_translations)))
```

### Algorithms and Data Structure

* To create this converter, firstly 3 main dictionaries and 1 additional dictionary were used.

```
#Dictionaries:

digit_place_translations = {100:"жүз",1000:"миң",1000000:"миллион"}
# Will be abbreviated as "dpt"

ones_translations = {0:"нөл", 1:"бир", 2:"эки", 3:"үч", 4:"төрт", 5:"беш", 6:"алты", 7:"жети", 8:"сегиз", 9:"тогуз"}
# Will be abbreviated as "ot"

tens_translations = {1:"он", 2:"жыйырма", 3:"отуз", 4:"кырк", 5:"элүү", 6:"алтымыш", 7:"жетимиш", 8:"сексен", 9:"токсон"}
# Will be abbreviated as "ot"
```

* Five functional blocks of codes, concluded inside the functions.
```
1). # Returns number, if it's equal to zero or million, because these numbers outside the main rule
def exceptional_nums (n,dpt, ot):

2). # To avoid errors, integrated the condition do not allow remaining code to work.
    if exceptional_nums(number, digit_place_translations, ones_translations) is False:
    
        # Divides the initial number in numbers for easy translation, according the kyrgyz grammar, and save them into additional dictionary
        def grammatical_dict(n):
        
3)  # Writes the thousands of initial number in Kyrgyz
    def kyrgyz_numbers_th(n,dpt,tt,ot):
    
4). # Writes the remaining of initial number after written thousands. (In Kyrgyz)
    def kyrgyz_numbers_remain(n, dpt, tt, ot):
    
5). # General Output. It deletes unnecessary spaces from the left and right sides
    def kyrgyz_output(thousands,remaining):
```
Scheme looks like ![this](https://drive.google.com/file/d/11f_bGsS9Inj41doP6-LD6_RxW10abxti/view?usp=drive_link)
### Screenshots project

Screenshorts is [here](https://drive.google.com/drive/folders/1lnxCh7gOWOs16rtiQsuoYFQihW3CPl_S?usp=drive_link)

### Conclusion

The Number to Text Converter successfully translates integers from 0 to 1000000 into grammatically accurate Kyrgyz text.
Organaised data and step-by-step solution using functions makes code readable.
This Project helped me to practice real data organization and optimization.