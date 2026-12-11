

def best_scores(map_scores):
    score={}
    for x in map_scores:
        y,z=x
        if y in score:
            if score[y] < z:
                score[y]=z
        else:
            score[y]=z

    return score



map_scores=best_scores([("a", 0)])
print(map_scores)

    


