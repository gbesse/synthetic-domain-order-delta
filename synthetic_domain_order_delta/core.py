
def run(data):
    baseline,generated=data["baseline"],data["generated"]
    for values in (baseline,generated):
        if not isinstance(values,list) or len(values)>500 or any(not isinstance(x,str) or not x for x in values) or len(set(values))!=len(values):
            raise ValueError("categories")
    order={v:i for i,v in enumerate(generated)}
    common=[v for v in baseline if v in order]
    return dict(missing=[v for v in baseline if v not in order],extra=sorted(set(generated)-set(baseline)),
                inversion_count=sum(order[a]>order[b] for i,a in enumerate(common) for b in common[i+1:]))
