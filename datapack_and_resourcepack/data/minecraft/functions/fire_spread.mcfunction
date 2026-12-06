# Flame Mace - Fire Spread on Hit
# Applies fire to mobs within 5 blocks when hitting with flame mace

execute as @a[nbt={SelectedItem:{id:"minecraft:mace",components:{minecraft:custom_model_data:1b}}}] at @s run effect give @s fire_resistance 1 0 true
execute as @a[nbt={SelectedItem:{id:"minecraft:mace",components:{minecraft:custom_model_data:1b}}}] at @s run effect give @e[type=!player,distance=..5] fire 5 0 true