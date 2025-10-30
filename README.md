# Couzin Model
[Collective Memory and Spatial Sorting in Animal Groups](https://pdf.sciencedirectassets.com/272314/1-s2.0-S0022519300X02330/1-s2.0-S0022519302930651/main.pdf?X-Amz-Security-Token=IQoJb3JpZ2luX2VjEN3%2F%2F%2F%2F%2F%2F%2F%2F%2F%2FwEaCXVzLWVhc3QtMSJHMEUCIQCy87gvbImSWmPEUm5XxLY%2FK6vnwLMlOamXPU2RnjUFSAIgWolSO8jSk2XoNiN%2FeL9XdLQzqtGJlmjyeDPL1LOuW%2F8qzAQIRRAFGgwwNTkwMDM1NDY4NjUiDAleGNWNh2ix4nZLtiqpBCmVH0mZ%2BBfrX8U8UHh8l2BSdImwzBFAiQQizK0IHZaQtgwfyaRBwMieLRClN6dpy43vElw5j8vIEQl7dtyB8Rt8QShrjf9YVmooRbwprr6gOnkM8qOmMKFdPjbGpL46I%2BNV8lCBpgtJsEa8pS5bH953eQ2%2BiKeJQxuZNQdWcgrzc%2BXPhc6SR7A3j0MmTDb5NpES3hN1F771pdt1CnWs90CFjQaA1zoFglVDeTVoFKRMb%2BjGffbV8l%2B1Nzun5Vuh0QftoUg97r9g3lmKAYvq1sknzXWQJcmyvUKmGweAzrWNc1FgMKTz1wNwc4wLmYUid%2BdfW57DSkiqirN8LuBhaOdbxbF0zjgo5OHmJ22b64UX8QZQzSScjcgyaN6VXpSj5pIVzcPvjEeQw7pgizGxBRQmD9kIZJcwsS%2BX6P6ljh81oj8gcO%2FmE3dek2AtyZcVuXZP%2FnjpagRNke84i1DLYWxIjrfW5tcxHfRufpcGnEDkLaUuGZwH0qMiUxGI1ZtEHntg9BZbXYN0WMLBb8g82QMcTl8s8fOOQNm%2BFSOWVP8nX0Mf3gYlJqOWARDfNlEdGI%2F%2F%2Bf547X%2BPs9YahklU3uQiSqhH8IP1FPR%2Bn53JDMtEBakeLt5YGPTlh9UG8PG8Sb7P8tkJyzfAbdSyIHkKdfo7HP%2BhwrcRY78LO9C7zsNlUlq%2FpkKmRgDIIe6Pr4dnFTiMiQJMbAka%2FITE%2B4aMhGmopyKiNuPqeRQwkaSangY6qQFtiu3OsYGgxM31Y%2FrYmUiTrRQqVHFbGyvpVNzErt4tNOsu3C96SNTpFdg8INArYbkz%2BdWBtEpf5w5SsZZ1rde8bpCElSHBVI4u%2BJBRYVVyLpc%2BS1%2BvaVu9SQelHPe0LVadfc23dRGIGYtPLQ4p6qdz5AcRaZvIJLR4te6nhjoldVueGX%2BzxC6IcJBwuszKfUdODJZLAvWsJyq97Z4iiRcZkKlAlY7mRjk%2B&X-Amz-Algorithm=AWS4-HMAC-SHA256&X-Amz-Date=20230117T131329Z&X-Amz-SignedHeaders=host&X-Amz-Expires=300&X-Amz-Credential=ASIAQ3PHCVTY4U2TN4WB%2F20230117%2Fus-east-1%2Fs3%2Faws4_request&X-Amz-Signature=a91949e21c6b88b1a172fe89fb839350abcb8ad421298628d819d366649d79a1&hash=e66bd5f183113dc84d930e1669a695dfd27a8c983e6d3b458d855442c187e59f&host=68042c943591013ac2b2430a89b270f6af2c76d8dfd086a07176afe7c76c2c61&pii=S0022519302930651&tid=spdf-495bad28-1c3e-4cca-9922-c6f317e537f1&sid=8a3d7ae7358ed645cc39967-a34c34121bdbgxrqb&type=client&tsoh=d3d3LnNjaWVuY2VkaXJlY3QuY29t&ua=0a1259590402525f505904&rr=78af5937df936659&cc=pt)

This is a multi-agent formulation for collective behavior, following the 2 rules:

>   1. Individuals attempt to maintain a minimum distance between themselves and others at all times. This rule has the highest priority.
>   2. If individuals are not performing an avoidance manoeuvre (rule 1) they tend to be attracted towards other individuals (to avoid being isolated) and to align themselves with neighbours.

Therefore, the desired direction for each individual for the successive time depends on its neighbors positions:

>   1. If any neighbor is present in the zone of repulsion (*zor*) - modelled as a sphere, centred on the individual, with radius $r_r$ - individual i responds by moving away from neighbours within this zone: $$ d_r(t + T) = { - \sum_{j!=i}^{n_r}  r_{ij} \over { || \sum_{j!=i}^{n_r}  r_{ij} ||} }$$

where $ r_{ij} = (cj – ci)/||(cj – ci)|| is the unit vector in
the direction of neighbour j. If $n_r > 0$, the desired direction $ d_i(t + T) = d_r(t + T) $.

>   2. If $n_r = 0$, the individual responds to others within the "zone of orientation" (*zoo*) and the "zone of attraction" (*zoa*). These zones are spherical, except for a volume behind the individual within which neighbours are undetectable (360º -  $\alpha$, where $\alpha$ is the perception field).

>>>>   The widths of these zones are defined as $ w_o = r_o - r_r $ and $ w_a = r_a - r_o $.
>>>>   An individual will attempt to align itself with
neighbours within the zone of orientation, giving: $$ d_o(t + T) = { \sum_{j=1}^{n_o}  v_{j} \over { || \sum_{j=1}^{n_o}  v_{j} ||} }$$

>>>>   and towards the positions of individuals within
the zone of attraction: $$ d_a(t + T) = { \sum_{j!=i}^{n_a}  r_{ij} \over { || \sum_{j!=i}^{n_r}  r_{ij} ||} }$$

>>>>   If neighbours are found in both zones, then $ d_i(t + T) = { {1 \over 2}(d_o(t + T) + d_a(t + T)) \over ||{1 \over 2}(d_o(t + T) + d_a(t + T)||) }.

In the eventuality that the social forces result in a zero vector, or if no individuals are detected, then $ d_i(t + T) = v_i(t) $.

After the above process has been performed for every individual, they turn towards the direction vector $ d_i(t + T)$ by the turning rate $\theta$: Provided the angle between $v_i(t)$ and $ d_i(t + T)$ is less than the maximum turning angle $\theta$t, then $ v_i(t + T) = d_i(t + T) $. if not, the individual rotates by $\theta$t towards the desired direction. To simplify the analysis of parameter space initially we assume that individuals move at a constant speed of s units per second.

# Future work notes

1.  Implement the blind range/perception dield propertie (not done yet).
2.  Simulate stochastic effects by modifying  $ d_i(t + T)$ by rotating it by an angle taken at random from a spherically wrapped Gaussian distribution with the standard deviation being a model parameter. 
3.  Add group/global properties of interest to be calcutated and collected with the DataCollector class.


