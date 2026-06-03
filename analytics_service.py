import os
import time
from docx import Document

# إعداد شجرة التصنيف المحددة مسبقاً (Predefined Classification Tree)
CLASSIFICATION_TREE = {
    "Technology": ["cloud", "computing", "ai", "artificial", "software", "network", "cybersecurity", "intelligence", "data"],
    "Business & Economy": ["finance", "business", "market", "economy", "growth", "budget", "corporate", "management"],
    "Academic & Learning": ["university", "student", "academic", "course", "research", "graduation", "learning", "paper"]
}

def analyze_documents():
    print("=" * 60)
    print("      CLOUD-BASED DOCUMENT ANALYTICS SERVICE - RUNNING      ")
    print("=" * 60)
    
    folder_path = "data"
    if not os.path.exists(folder_path):
        print("[ERROR] 'data' folder not found! Please run the first code first.")
        return

    # 1. جلب الملفات وحساب الحجم الكلي (Data Ingestion & Storage Metrics)
    start_time = time.time()
    files = [f for f in os.listdir(folder_path) if f.endswith('.docx')]
    total_files = len(files)
    total_size_bytes = sum(os.path.getsize(os.path.join(folder_path, f)) for f in files)
    total_size_kb = total_size_bytes / 1024
    
    print(f"[📊 Storage Statistics]:")
    print(f"   - Total Documents Tracked: {total_files}")
    print(f"   - Total Storage Volume: {total_size_kb:.2f} KB\n")

    # 2. استخراج العناوين والفرز الأبجدي (Metadata extraction & Alphabetical Sorting)
    sorting_start = time.time()
    document_records = []
    
    for file in files:
        file_path = os.path.join(folder_path, file)
        doc = Document(file_path)
        
        # استخراج العنوان الداخلي (أول سطر/عنوان في الملف) كـ Metadata العنوان
        title = file.split('.')[0].replace('_', ' ').title()
        if doc.paragraphs:
            for p in doc.paragraphs:
                if p.text.strip():
                    title = p.text.strip()
                    break
        
        # قراءة النص كاملاً للبحث والتصنيف
        full_text = " ".join([p.text.lower() for p in doc.paragraphs])
        document_records.append({'filename': file, 'title': title, 'text': full_text})
    
    # الفرز الأبجدي حسب العنوان المستخرج وليس اسم الملف
    sorted_records = sorted(document_records, key=lambda x: x['title'])
    sorting_time = (time.time() - sorting_start) * 1000 # بالملي ثانية

    print(f"[🗂️ Metadata-Based Sorting Execution]:")
    print(f"   - Sorting Operation Time: {sorting_time:.4f} ms")
    print("   - Sorted Documents (Alphabetically by Internal Title):")
    for idx, rec in enumerate(sorted_records, 1):
        print(f"     {idx}. Title: \"{rec['title']}\" (File: {rec['filename']})")
    print()

    # 3. تصنيف المستندات التلقائي (Automated Document Classification)
    classification_start = time.time()
    classified_counts = {cat: 0 for cat in CLASSIFICATION_TREE}
    classified_counts["Unclassified"] = 0
    
    print(f"[🌿 Automated Classification Tree Tree-Walk Output]:")
    for rec in sorted_records:
        assigned_category = "Unclassified"
        max_matches = 0
        
        # فحص الكلمات المفتاحية لبناء شجرة التصنيف
        for category, keywords in CLASSIFICATION_TREE.items():
            matches = sum(1 for word in keywords if word in rec['text'])
            if matches > max_matches:
                max_matches = matches
                assigned_category = category
                
        rec['category'] = assigned_category
        classified_counts[assigned_category] += 1
        print(f"   - Document: \"{rec['title']}\" ---> Category: [{assigned_category}]")
        
    classification_time = (time.time() - classification_start) * 1000
    print(f"   - Classification Operation Time: {classification_time:.4f} ms\n")

    # 4. محرك البحث الذكي (Intelligent Text Search Service)
    print(f"[🔍 Text Query & Content Analytics Engine]:")
    # محاكاة استعلام مركب يعبر عن الحوسبة السحابية والذكاء الاصطناعي والأبحاث الدراسية
    search_keywords = ["cloud", "software", "research"]
    print(f"   - Executing Cloud Query for keywords: {search_keywords}")
    
    search_start = time.time()
    search_results = []
    for rec in sorted_records:
        match_count = sum(1 for keyword in search_keywords if keyword in rec['text'])
        if match_count > 0:
            # محاكاة إبراز النص (Text Highlighting) عن طريق تكبير الكلمة في النتائج المستخرجة
            highlighted_text = rec['text']
            for keyword in search_keywords:
                highlighted_text = highlighted_text.replace(keyword, f"**{keyword.upper()}**")
            search_results.append((rec['title'], match_count, highlighted_text[:120] + "..."))
            
    search_time = (time.time() - search_start) * 1000
    
    print(f"   - Search Query Processing Time: {search_time:.4f} ms")
    print(f"   - Matching Documents Found: {len(search_results)}")
    for title, count, snippet in search_results:
        print(f"     * Document Title: \"{title}\" (Matches: {count})")
        print(f"       [Highlighted Snippet]: {snippet}")
    print("=" * 60)
    
    # الإحصائيات الكلية المطلوبة للجدول النهائي في التقرير
    total_processing_time = (time.time() - start_time) * 1000
    print("\n📊 SUMMARY FOR PROJECT REPORT TABLES:")
    print(f"1. Total Dataset Size: {total_size_kb:.2f} KB")
    print(f"2. Sorting Time: {sorting_time:.4f} ms")
    print(f"3. Classification Time: {classification_time:.4f} ms")
    print(f"4. Search Time: {search_time:.4f} ms")
    print(f"5. Total Cloud Service Runtime: {total_processing_time:.4f} ms")
    print("=" * 60)

if __name__ == "__main__":
    analyze_documents()
