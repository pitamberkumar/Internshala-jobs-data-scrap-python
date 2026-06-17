import requests 
from bs4 import BeautifulSoup
import pandas as pd 

job_title=[]
company=[]
location=[]
monthly_stipend=[]
duration=[]
about_job=[]
job_skill=[]


print("Scraping shuru ho rahi hai...")
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
}

for i in range(1,4):
    url = f"https://internshala.com/internships/page-{i}"
    r=requests.get(url,headers=headers)
    # print(r.status_code)
    # print(r.text[:1000])
    soup=BeautifulSoup(r.text,"lxml")

    boxes=soup.find_all("div",class_="individual_internship")
    # print(boxes)
    for box in boxes:
        a=box.find("a",class_="job-title-href")
        title=a.text.strip() if a else "No title"   
        job_title.append(title)
        
        b=box.find("p",class_="company-name")
        comp=b.text.strip() if b else "No company"  
        company.append(comp)
    
        c=box.find("span").find("a")
        loc=c.text.strip() if c else "No location"
        location.append(loc)
        
        d=box.find("span",class_="stipend")
        stip=d.text.strip() if d else "No Stipend"
        monthly_stipend.append(stip)    

        
        e=box.find("div",class_="row-1-item").find("span")
        dur=e.text.strip() if e else "No stipend"
        duration.append(dur)
        
        f=box.find("div",class_="text")
        job=f.text.strip() if f else "No Job"   
        about_job.append(job)
        
        # g=box.find("div",class_="job_skills")
        skills = [s.text.strip() for s in box.find_all("div", class_="job_skill")]
        job_skill.append(skills)

    # print(f"Page {i}: {len(boxes)}")
    # print(i, r.url)
    # print("boxes =", len(boxes))


# print(len(about_job))                                
# print(job_title)
# print(company)
# print(location)
# print(monthly_stipend)
# print(duration)
# print(len(job_skill))

df=pd.DataFrame({
    "Job":job_title,
    "Company_name":company,
    "Location":location,
    "Monthly_Stipend":monthly_stipend,
    "Duration":duration,
    "About_Job":about_job,
    "Job_Skill":job_skill
})
print(df)

# Excel file mein save karna
file_name = "Internshala_Jobs_Fast_21.xlsx"
df.to_excel(file_name, index=False)
print(f"\nData successfully saved to '{file_name}'")


