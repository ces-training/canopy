# -*- coding: utf-8 -*-
"""Câu lệnh 3 lưới 3x3 (27 ô) cho tranh cảnh truyện Canopy Unit 1 (ngày 5-12). Không gọi API ở đây."""
import json
HEAD = ("A 3x3 grid of 9 separate children's picture-book illustrations on one square sheet, separated by thin plain white gutters, "
        "no borders, no frames, every panel the same size. Same flat colourful clean-outline cartoon style and the same characters in every panel, "
        "matching the reference image exactly. The reference image shows, in the top row from left to right: Bong, Leo, Xiaomei, Anna, Mr Nam, and Bong's mum; "
        "in the bottom row: a classroom, a school yard and a park, to reuse as backgrounds. "
        "Bong is a girl with long dark brown hair in a high ponytail, a red t-shirt with a yellow star, blue jeans and red sneakers. "
        "Leo is a boy with curly light-brown hair, an olive-green jacket, dark grey trousers, a navy backpack and grey sneakers. "
        "Xiaomei is a girl with two black hair buns with red flowers and a red Chinese-style dress with black leggings. "
        "Anna is a girl with long wavy brown hair, a red flower clip, a red coat with a white collar and blue jeans. "
        "Mr Nam is a young man with short black hair, a light blue shirt and navy trousers. Bong's mum has long black hair and a coral-coloured dress. "
        "Everyone keeps the same clothes in every panel unless the panel says pyjamas or swimming. Every person has exactly two arms, two legs and five fingers on each hand. "
        "No text, no letters, no numbers and no panel numbers anywhere in the picture. A calendar is a grid of small empty squares with one yellow star on one square. "
        "Each panel is a complete scene with a background and at most four characters. ")
A = [
 "Panel 1 (top-left): Morning in a bright home kitchen. Bong sits at a breakfast table with a bowl of cereal and a glass of milk and looks up curiously at her mum who stands beside her. A wall calendar hangs behind them.",
 "Panel 2 (top-middle): The same kitchen. Bong's mum smiles and points at the wall calendar, which is a grid of small empty squares with one yellow star on the first square of the second row. Bong looks at it, happy.",
 "Panel 3 (top-right): A sunny morning at the school gate of the school yard. Bong waves hello to Mr Nam and to Leo, who waves back. A few classmates walk in behind them.",
 "Panel 4 (middle-left): Saturday morning in Bong's bedroom, sunshine through the window. Bong in pink pyjamas stretches both arms up and smiles, her school bag hanging unused on the door.",
 "Panel 5 (middle-middle): Bong in pink pyjamas lies on the living-room sofa reading a picture book, smiling and relaxed. Her mum brings her a cup of juice.",
 "Panel 6 (middle-right): A sunny beach with golden sand and gentle waves and a striped beach umbrella. Bong and Leo kneel on the sand and pick up seashells and put them into a small red bucket.",
 "Panel 7 (bottom-left): A bright blue swimming pool on a sunny day. Bong and Leo sit side by side on the edge of the pool in their usual clothes with their trousers rolled up and their feet in the water, laughing.",
 "Panel 8 (bottom-middle): Late afternoon in the park. Bong waves goodbye to Leo, who waves back from the path as he walks away with his backpack.",
 "Panel 9 (bottom-right): A classroom wall with a big year chart made of twelve empty squares in three rows of four. Bong and Anna stand in front of it, pointing at it and counting on their fingers.",
]
B = [
 "Panel 1 (top-left): Leo stands in front of the big year chart of twelve empty squares, both hands raised in the air, counting. Bong and Anna watch him and clap.",
 "Panel 2 (top-middle): Bong, Leo and Anna hold up the big year chart together with both arms stretched up, cheering, with a little confetti falling.",
 "Panel 3 (top-right): In the classroom Mr Nam points to a monthly calendar on the wall. Bong raises her hand to answer, smiling. Leo and Anna sit at their desks.",
 "Panel 4 (middle-left): Leo points to one square of a calendar that has a small orange autumn leaf on it. Bong stands beside him and nods.",
 "Panel 5 (middle-middle): Sunday morning in Bong's bedroom. Bong in pink pyjamas jumps on her bed with a huge happy smile and both arms up. Her school bag is on the floor.",
 "Panel 6 (middle-right): Bong's mum calmly points at a wall calendar with a yellow star on one square. Bong in pink pyjamas looks at the calendar, puzzled, with her head tilted.",
 "Panel 7 (bottom-left): Bong in pink pyjamas raises one finger in the air with wide surprised happy eyes, as if she just understood. Her mum smiles beside her.",
 "Panel 8 (bottom-middle): In the kitchen Bong's mum and Bong both look up and to the right towards a clock on the wall that is outside the picture. Do not draw any clock face. Bong's mum points upward.",
 "Panel 9 (bottom-right): Bong lies in bed in pink pyjamas, just waking up, rubbing one eye with her fist and yawning, morning light in the room.",
]
C = [
 "Panel 1 (top-left): In the kitchen Bong's mum points upward at the wall, outside the picture. Do not draw any clock face. Bong in pyjamas looks up where her mum points, listening.",
 "Panel 2 (top-middle): Bong in pink pyjamas is startled, with both hands on her cheeks and her mouth wide open, her school bag on the floor beside her.",
 "Panel 3 (top-right): In the classroom Mr Nam puts a round cake with red strawberries on a table. Bong, Leo and Anna stand around it, smiling and clapping.",
 "Panel 4 (middle-left): A sunny road to school with trees. Bong and Leo walk side by side with their backpacks, happy, in the morning light.",
 "Panel 5 (middle-middle): Bong, Leo and Xiaomei sit by a swimming pool in their usual clothes, feet in the water, smiling, with a sunny blue sky.",
 "Panel 6 (middle-right): At the zoo. Bong, Leo, Anna and Xiaomei stand at a wooden fence and look happily at two brown monkeys climbing on tree branches.",
 "Panel 7 (bottom-left): In the school yard Bong and Leo give each other a high five, laughing.",
 "Panel 8 (bottom-right middle): Afternoon at the school gate. Mr Nam and the children Bong, Leo and Anna wave goodbye with big smiles.",
 "Panel 9 (bottom-right): Anna holds up a big wall calendar of small empty squares with one yellow star on a square, smiling at the camera, in the classroom.",
]
GRIDS = {'A': A, 'B': B, 'C': C}

HEAD_R = HEAD + ("IMPORTANT: Bong ALWAYS has her long dark brown hair in a high ponytail tied with a red hair tie, in every panel including when she wears pyjamas or lies in bed, and she never has bangs or a fringe and never has hair buns. "
                 "Bong's pyjamas are always pink with white buttons. Only Xiaomei has two hair buns. ")
R = [
 "Panel 1 (top-left): Sunday morning in Bong's bedroom, sunshine through the window. Bong in pink pyjamas, with her high ponytail swinging, jumps on her bed with a huge happy smile and both arms up. Her school bag lies on the floor. Bong is the only person in the panel.",
 "Panel 2 (top-middle): A kitchen. Bong's mum smiles and points upward with one finger at a round wall clock hung high on the wall. The clock has a plain white face and a blue rim and its face is completely empty: no hands, no numbers and no marks at all. Bong in pink pyjamas with her high ponytail looks up at the clock, listening.",
 "Panel 3 (top-right): Bong lies in bed in pink pyjamas, just waking up, rubbing one eye with her fist and yawning, her high ponytail with a red hair tie resting on the pillow, morning light through the window.",
 "Panel 4 (middle-left): Bong in pink pyjamas, with her high ponytail tied with a red hair tie, is startled, with both hands on her cheeks and her mouth wide open. Her navy school bag stands on the floor beside her. Plain bedroom wall behind her.",
 "Panel 5 (middle-middle): Bong's mum calmly points at a wall calendar with a yellow star on one square. Bong in pink pyjamas, with her high ponytail tied with a red hair tie, looks at the calendar, puzzled, with her head tilted and a hand on her chin.",
 "Panel 6 (middle-right): Bong's bedroom in the morning. Bong in pink pyjamas, with her high ponytail, bounces on the bed with her knees bent, arms wide open and a big smile, seen from the side. A school bag hangs on the back of a chair.",
 "Panel 7 (bottom-left): A kitchen seen from a slightly different angle. Bong's mum stands on the left and points up with one finger at a round wall clock on the right side of the wall. The clock has a plain white face and a blue rim and its face is completely empty: no hands, no numbers, no marks. Bong in pink pyjamas with her high ponytail looks up at it.",
 "Panel 8 (bottom-middle): Leo stands in front of a big year chart on the wall made of twelve empty squares in three rows of four. He raises one hand and counts. Bong and Anna stand beside him and clap.",
 "Panel 9 (bottom-right): Bong, Leo and Anna hold up a big year chart made of twelve empty squares in three rows of four, with both arms stretched up, cheering, with a little confetti falling.",
]
GRIDS['R'] = R
HEADS = {'R': HEAD_R}
def prompt(k): return HEADS.get(k, HEAD) + ' '.join(GRIDS[k])
if __name__ == '__main__':
    bad = ['circle', 'ring', 'highlight', 'quack', 'meow']
    for k in GRIDS:
        p = prompt(k).lower()
        print(k, len(GRIDS[k]), 'ô,', len(p), 'ký tự', [w for w in bad if w in p.replace('bring', '').replace('stretching', '')])
    json.dump({k: prompt(k) for k in GRIDS}, open('prompts.json', 'w'), ensure_ascii=False, indent=1)
