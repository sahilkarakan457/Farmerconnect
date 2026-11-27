import os
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CropConsultationForm
from .models import CropConsultation

def build_advice(crop, issue):
    text=issue.lower()
    if any(x in text for x in ['yellow','yellowing','pale']):
        return ('Possible causes include nutrient deficiency, waterlogging, root stress or natural leaf ageing. Check whether older or newer leaves are affected, inspect soil drainage, and compare symptoms across plants. A soil test is the safest basis for fertilizer decisions.')
    if any(x in text for x in ['spot','spots','fungus','fungal','mildew','rot']):
        return ('Leaf spots or rotting can have fungal, bacterial or environmental causes. Remove badly affected plant debris, avoid overhead watering where practical, improve airflow, and photograph both sides of affected leaves. Confirm the cause with a local agriculture officer before applying a pesticide.')
    if any(x in text for x in ['insect','pest','worm','caterpillar','aphid']):
        return ('Inspect the underside of leaves and growing tips, identify the insect and estimate how many plants are affected. Use field sanitation and physical removal where suitable; consider locally approved integrated pest-management options. Do not mix or apply pesticides without label and local expert guidance.')
    if any(x in text for x in ['wilting','dry','drought','water']):
        return ('Check soil moisture 5–10 cm below the surface, irrigation uniformity and drainage. Wilting may result from either too little water or waterlogged roots. Water according to crop stage and local conditions rather than a fixed schedule.')
    return ('Start with a field inspection: note crop variety and growth stage, when the problem began, affected area, recent rainfall/irrigation and any recent input applications. Compare healthy and affected plants and take clear photos. Seek confirmation from your local Krishi Vigyan Kendra or agriculture officer before chemical treatment.')

@login_required
def assistant(request):
    form=CropConsultationForm(request.POST or None)
    answer=None
    if request.method=='POST' and form.is_valid():
        consult=form.save(commit=False); consult.user=request.user
        # Safe local guidance is always available. Optional OpenAI integration can be enabled with a key.
        consult.answer=build_advice(consult.crop,consult.issue)
        api_key=os.getenv('OPENAI_API_KEY')
        if api_key:
            try:
                from openai import OpenAI
                client=OpenAI(api_key=api_key)
                response=client.chat.completions.create(model=os.getenv('OPENAI_MODEL','gpt-4o-mini'),messages=[{'role':'system','content':'You are an agricultural information assistant. Give cautious, practical, non-diagnostic guidance. Do not prescribe pesticide doses or invent local regulations. Encourage confirmation by a local agriculture expert.'},{'role':'user','content':f'Crop: {consult.crop}\nLocation: {consult.location}\nProblem: {consult.issue}'}],temperature=0.3)
                consult.answer=response.choices[0].message.content
            except Exception:
                messages.warning(request,'AI service was unavailable; showing built-in general guidance instead.')
        consult.save(); answer=consult.answer; form=CropConsultationForm()
    history=CropConsultation.objects.filter(user=request.user)[:8]
    return render(request,'farmhelp/assistant.html',{'form':form,'answer':answer,'history':history})
