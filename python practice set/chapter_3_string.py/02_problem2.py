letter = ''' Dear <|Name|>,
            You are selected!
            <|Date|> '''

print(letter.replace("<|Name|>", "Raghav").replace("<|Date|>", "27 December2024"))