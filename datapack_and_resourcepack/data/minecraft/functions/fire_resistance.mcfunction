# Flame Mace - Fire Resistance Grace
# Applies fire resistance to player holding the flame mace (custom_model_data:1)

execute as @a[nbt={SelectedItem:{id:"minecraft:mace",components:{minecraft:custom_model_data:1b}}}] at @s run effect give @s fire_resistance 1 0 true