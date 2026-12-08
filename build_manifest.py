"""Maintain the submission index without inventing student completion evidence."""
import csv
from pathlib import Path

ROOT=Path(__file__).resolve().parent
BASE='https://github.com/fallsr2005/capstone-integrated-financial-analysis-system'

def main():
    path=ROOT/'manifest.csv'
    if path.exists():
        raise SystemExit('Manifest already exists; edit deliberately rather than overwrite student links.')
    fields=['item','required','location_or_url','title','duration_or_as_of','timestamp_index','access_checked','frozen_commit_or_hash','notes']
    def row(item,required,location,title,notes='',duration=''):
        return {'item':item,'required':required,'location_or_url':location,'title':title,'duration_or_as_of':duration,
                'timestamp_index':'','access_checked':'PENDING: instructor access to private repository','frozen_commit_or_hash':'PENDING_FINAL_FREEZE','notes':notes}
    def link(path): return BASE+'/blob/main/'+path
    rows=[
        row('Repository','yes',BASE,'Integrated Target and portfolio system','Private repository. Student must grant instructional team access; local setup and developer tests are not access confirmation.'),
        row('Research evolution','no','N/A','Editions A/B not submitted for this capstone','Current capstone and student checklist override generic edition/PDF examples.'),
        row('Visible executed output','yes',link('outputs/reproduced-results.json'),'Actual developer reference and stress outputs','Actual run timestamp inside file; not a student AI-off record.'),
        row('Decision memo','yes',link('docs/decision-memo.md'),'Two-part committee recommendation draft','Student final recommendation/policy review pending; attach the same Markdown file in Brightspace.'),
        row('Validation and AI use','yes',link('docs/validation-and-ai-use.md'),'Evidence graph and validation record','Student locked prediction/run/reconciliation and real AI challenge remain incomplete; attach same Markdown.'),
        row('Video 1','yes','PENDING_ACTUAL_YOUTUBE_URL','Building with AI and checked output','Actual recording and student-confirmed checks pending.','Maximum 6:00'),
        row('Transcript video 1','yes',link('docs/transcript-video-1.txt'),'Actual Video 1 transcript','NOT YET CREATED: preparation script is not a transcript.'),
        row('Video 2','yes','PENDING_ACTUAL_YOUTUBE_URL','Technical overview and validation','Actual recording and student-confirmed checks pending.','Maximum 10:00'),
        row('Transcript video 2','yes',link('docs/transcript-video-2.txt'),'Actual Video 2 transcript','NOT YET CREATED: corrected final recording captions required.'),
        row('Video 3','yes','PENDING_ACTUAL_YOUTUBE_URL','Committee presentation with live system opening','Actual recording, closing ask and student-confirmed checks pending.','Maximum 8:00'),
        row('Transcript video 3','yes',link('docs/transcript-video-3.txt'),'Actual Video 3 transcript','NOT YET CREATED: corrected final recording captions required.'),
        row('Optional deployed output','no','N/A','No public deployment','Local runnable system provided; no deployment claim.'),
        row('Launch-post draft','yes',link('docs/launch-post.md'),'Connecting valuation to a portfolio decision','Approximately 800 words. Publishing optional and not graded; final student review pending.'),
        row('AI component pointer','yes',link('ai_review.py'),'Purdue GenAI evidence challenge','run_genai_review calls the actual API; validate_review guards output; committee_gate withholds release. Actual model receipt and independent challenge still pending.'),
    ]
    with path.open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');writer.writeheader();writer.writerows(rows)
    print('Created fourteen-row working manifest; incomplete evidence explicitly identified.')

if __name__=='__main__':main()
