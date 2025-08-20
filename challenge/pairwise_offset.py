def pairwise_offset(sequence, fillvalue='*', offset=0):
    output_len = len(sequence) + offset
    output = []
    for i in range(output_len):
        i_1 = i
        i_2 = i - offset     
        
        if (i_1 < len(sequence)):
            output_1 = sequence[i_1]
        else:
            output_1 = fillvalue
        if (i_2 < 0):
            output_2 = fillvalue
        else:
            output_2 = sequence[i_2]
        
        output.append((output_1, output_2))

    return output
