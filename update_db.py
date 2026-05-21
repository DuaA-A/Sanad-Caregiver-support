import re

with open('src/services/localInteractionsDb.js', 'r', encoding='utf-8') as f:
    content = f.read()

# Add drug groups
content = content.replace(
"""// 9. Antibiotics - Specific
const amoxicillinGroup = ['amoxicillin', 'amoxil', 'augmentin', 'hibiotic', 'curam', 'flumox'];

const ADDITIONAL_ENTRIES = [""",
"""// 9. Antibiotics - Specific
const amoxicillinGroup = ['amoxicillin', 'amoxil', 'augmentin', 'hibiotic', 'curam', 'flumox'];

// 10. Antihypertensives
const antihypertensives = ['amlodipine', 'nifedipine', 'lisinopril', 'valsartan', 'losartan', 'norvasc', 'exforge', 'tareg', 'concor amlo'];

// 11. Sedatives & Sleep Meds
const sedativesGroup = ['diazepam', 'alprazolam', 'zolpidem', 'lorazepam', 'clonazepam', 'valium', 'xanax', 'lexotanil', 'rivotril', 'stilnox', 'night calm'];

const ADDITIONAL_ENTRIES = ["""
)

# Now, let's update some specific combinations.
# We will use regex to find the combination and replace its properties.

# 1. Donepezil + Bisoprolol (Bradycardic Agents)
content = re.sub(
r"(\.\.\.createCombinations\(cholinesteraseInhibitors,\s*bradycardicAgents,\s*\{)[^\}]*?(\n\s*\})\),",
r'''\1
    severity: 'Critical (Level 4)',
    description: 'بطء ضربات القلب (Bradycardia).\\nدوخة أو إغماء.',
    genderSpecifics: 'Females: Significantly higher risk of syncope-related falls leading to hip fractures (70% higher than males due to osteoporosis).',
    comment: 'قياس النبض بانتظام.\\nعدم الوقوف فجأة.\\nمراجعة الطبيب إذا ظهر:\\nدوخة شديدة.\\nإغماء.\\nضربات قلب بطيئة جدًا.\\nعدم إيقاف الدواء بدون استشارة الطبيب.',
    firstAid: {
      general: 'App Alert Example: “Monitor heart rate regularly and contact your physician if dizziness or fainting occurs.”',
      toxicity: 'RED FLAGS: Heart rate < 50 BPM, cold limbs, cold sweat, and full loss of consciousness (syncope).',
      emergencyProtocol: 'Emergency ER visit for ECG and standard IV Atropine injection to restore heart rate.',
      pregnancy: 'N/A',
      pediatric: 'N/A'
    }
  }),''',
content, flags=re.DOTALL)

# 2. Donepezil + Metformin
content = re.sub(
r"(\.\.\.createCombinations\(cholinesteraseInhibitors,\s*metforminGroup,\s*\{)[^\}]*?(\n\s*\})\),",
r'''\1
    severity: 'Moderate (Level 2)',
    description: 'اضطرابات بالمعدة.\\nفقدان الشهية.\\nاحتمالية عدم انتظام مستوى السكر بسبب قلة الأكل.',
    genderSpecifics: 'N/A',
    comment: 'متابعة مستوى glucose بانتظام.\\nعدم تخطي الوجبات.\\nتناول الدواء بعد الأكل إذا الطبيب أو الصيدلي سمح.\\nمراجعة الطبيب عند:\\nضعف شديد.\\nتعرق.\\nأعراض hypoglycemia.',
    firstAid: {
      general: 'App Alert Example: “Monitor blood glucose regularly and ensure consistent meals. Take medication after food to minimize stomach upset.”',
      toxicity: 'SYMPTOMS: Severe persistent nausea and diarrhea.',
      emergencyProtocol: 'Clinical review.',
      pregnancy: 'N/A',
      pediatric: 'N/A'
    }
  }),''',
content, flags=re.DOTALL)

# 3. Donepezil + NSAIDs (gastricIrritants)
content = re.sub(
r"(\.\.\.createCombinations\(cholinesteraseInhibitors,\s*gastricIrritants,\s*\{)[^\}]*?(\n\s*\})\),",
r'''\1
    severity: 'Major (Level 3)',
    description: 'زيادة احتمالية قرحة المعدة والنزيف.',
    genderSpecifics: 'Males: Elderly males who smoke or consume alcohol are at the highest risk for "silent" gastrointestinal bleeding.',
    comment: 'تناول الأدوية بعد الطعام.\\nمراقبة أي نزيف أو ألم معدة.',
    firstAid: {
      general: 'App Alert Example: “Take with food to reduce stomach upset. Watch for signs of stomach pain or bleeding and consult your doctor.”',
      toxicity: 'RED FLAGS: "Coffee-ground" vomit (digested blood), tarry black stool (Melena), and sharp anemia/hypotension.',
      emergencyProtocol: 'ER required for potential blood transfusion and IV Proton Pump Inhibitors (PPIs) to halt bleeding.',
      pregnancy: 'N/A',
      pediatric: 'N/A'
    }
  }),''',
content, flags=re.DOTALL)

# Let's insert new combinations at the beginning of ADDITIONAL_ENTRIES array:
# We find: const ADDITIONAL_ENTRIES = [
new_combinations = """
  // Memantine + Antihypertensives (e.g., Amlodipine)
  ...createCombinations(memantineGroup, antihypertensives, {
    severity: 'Moderate (Level 2)',
    description: 'زيادة الدوخة.\\nانخفاض ضغط الدم.\\nخطر السقوط لدى كبار السن.',
    genderSpecifics: 'N/A',
    comment: 'التحرك ببطء خاصة عند القيام.\\nشرب كمية كافية من المياه.\\nاستخدام دعم أثناء المشي لو لزم.\\nقياس ضغط الدم إذا ظهرت أعراض.',
    firstAid: {
      general: 'App Alert Example: “Risk of dizziness and falls may increase. Stand up slowly and monitor blood pressure.”',
      toxicity: 'N/A',
      emergencyProtocol: 'Clinical evaluation required if falls occur.',
      pregnancy: 'N/A',
      pediatric: 'N/A'
    }
  }),
  // Donepezil + Sedatives & Sleep Meds
  ...createCombinations(cholinesteraseInhibitors, sedativesGroup, {
    severity: 'Major (Level 3)',
    description: 'confusion.\\nexcessive sedation.\\nfalls.\\nworsening cognition.',
    genderSpecifics: 'Elderly: High risk of severe confusion and physical injuries from falls.',
    comment: 'تجنب القيادة أو المشي وحده.\\nتقليل الجرعات تحت إشراف طبي.',
    firstAid: {
      general: 'App Alert Example: “Increased risk of confusion and falls. Avoid driving and take precautions when walking.”',
      toxicity: 'RED FLAGS: Extreme lethargy, respiratory depression, or sudden delirium.',
      emergencyProtocol: 'ER evaluation if patient is unarousable.',
      pregnancy: 'N/A',
      pediatric: 'N/A'
    }
  }),
"""

content = content.replace("const ADDITIONAL_ENTRIES = [", "const ADDITIONAL_ENTRIES = [\n" + new_combinations)

with open('src/services/localInteractionsDb.js', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done updating interactions database")
