
# MULTI THREADING CODE FOR FAST RESULTS AND MORE DATA ABOVE 500 ROWS

import requests
from bs4 import BeautifulSoup
import pandas as pd
from concurrent.futures import ThreadPoolExecutor

# 1. Global Setup (Headers and common settings)
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36"
}

# 2. 🛠️ MAIN FUNCTION: Scrap the data from single page 
def scrape_internshala_page(page_num):
    page_data = [] # Every data is stored in the dictionary as list
    url = f"https://internshala.com/internships/page-{page_num}"
    
    try:
        # Timeout 10 seconds
        r = requests.get(url, headers=headers, timeout=10)
        if r.status_code != 200:
            print(f"Page {page_num} load nahi ho paya. Status: {r.status_code}")
            return page_data
        
        soup = BeautifulSoup(r.text, "lxml")
        boxes = soup.find_all("div", class_="individual_internship")
        
        for box in boxes:
            
            a = box.find("a", class_="job-title-href")
            title = a.text.strip() if a else "No title"   
            
            b = box.find("p", class_="company-name")
            comp = b.text.strip() if b else "No company"  
            
            c = box.find("span").find("a") if box.find("span") else None
            loc = c.text.strip() if c else "No location"
            
            d = box.find("span", class_="stipend")
            stip = d.text.strip() if d else "No Stipend"    
            
            e = box.find("div", class_="row-1-item").find("span") if box.find("div", class_="row-1-item") else None
            dur = e.text.strip() if e else "No duration"
    
            
            f = box.find("div", class_="text")
            full_job_text = f.text.strip() if f else "No Job"

#     if text greater than 120 characters/text then make it small 
            if len(full_job_text) > 120:
             job = full_job_text[:120] + "..."
            else:
                job = full_job_text
                
            
            skills = [s.text.strip() for s in box.find_all("div", class_="job_skill")]
            
            # append the all data in the dictionary
            page_data.append({
                "Job": title,
                "Company_name": comp,
                "Location": loc,
                "Monthly_Stipend": stip,
                "Duration": dur,
                "About_Job": job,
                "Job_Skill": skills
            })
            
        print(f"Successfully scraped Page {page_num}! Total jobs found: {len(boxes)}")
        
    except Exception as e:
        print(f"Error on Page {page_num}: {e}")
        
    return page_data



# 3.  MULTI-THREADING ENGINE EXECUTION
if __name__ == "__main__":
    print("Internshala ki parallel scraping shuru ho rahi hai...\n")
    
    #
    pages = list(range(1, 50)) 
    all_internships = []
    
    # 5 workers are worked  parallelly  (For internshala 5 speed is better)
    with ThreadPoolExecutor(max_workers=5) as executor:
        # executor.map saare pages ko automatic function mein baant dega
        results = executor.map(scrape_internshala_page, pages)
        
        # Saare workers ka data ek badi list mein jodna
        for result in results:
            all_internships.extend(result)

    print("\nScraping poori ho gayi!")

    # 4. DATAFRAME & EXCEL SAVING
    df = pd.DataFrame(all_internships)
    
    print("\n--- Dataframe Shape ---")
    print(df.shape)  
    
    # Saving in the excel file 
    file_name = "Internshala_Jobs_Fast_2.xlsx"
    df.to_excel(file_name, index=False)
    print(f"\nData successfully saved to '{file_name}'")
