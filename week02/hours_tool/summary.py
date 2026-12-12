def summarize(rows):
    summary={}
    summary['planned']=sum(read['planned'] for read in rows)
    summary['actual']=sum(read.get('actual',0) for read in rows)
    summary['average']=sum(read.get('actual',0) for read in rows)/len(rows)
    x=max(rows, key=lambda r:r["actual"])
    summary['best_day']=x['date']
    return summary