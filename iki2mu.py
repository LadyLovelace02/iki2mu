import os
import io
import re

# things I need to convert:
# [[link]] -> `[link]
# [[text|link]] -> `[text`link]
# _text_ -> `_text`_
# **text** -> `!text`!
# # -> > (only at the start of lines followed by either another # (in which case replace with another >) or a space)
# title</cr>======== -> > title
# title</cr>-------- -> >> title
# ![name](path) -> ???
# ```code``` -> ???
# [^title]: name, "title", year, [link](link) -> ???

def convert(filename):
    file = open(filename, 'r')
    strippedname = filename.strip(".mdwn")
    micronfilename = strippedname + ".mu"
    text = file.read()
    # now do the complex regex wizardry
    # [[link]] -> `[link]
    #  " \[\[\w+\]\] " link WIP
    #  " _.+_ " italic

    # for all "**" replace with "`!"
    text = re.sub(r"\*\*", "`!", text)

    # write to file
    with open(micronfilename, "w") as fp:
        fp.write(text)


def main():
    directory = os.fsencode('./permacomputing/')
    for file in os.listdir(directory):
        filename = os.fsdecode(file)
        if filename.endswith(".mdwn"):
            convert(filename)
            continue


if __name__=="__main__":
    main()
