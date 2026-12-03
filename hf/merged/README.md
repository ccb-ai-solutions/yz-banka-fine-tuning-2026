---
license: apache-2.0
language:
- tr
base_model: Qwen/Qwen3.5-9B
base_model_relation: finetune
library_name: transformers
pipeline_tag: text-generation
datasets:
- ccb-ai-solutions/yz-banka-fine-tuning-2026
tags:
- rag
- banking
- turkish
- grounded-generation
- merged
---

# yz-banka-fine-tuning-2026-merged

lora-p4 adapter'ının Qwen3.5-9B ağırlıklarına merge edilmiş hâli (bf16). Model Türkçe banka ve şirket sorularını yalnızca verilen chunk'lara dayanarak cevaplar, kaynağı `[Kn]`
biçiminde gösterir ve cevap belgelerde yoksa "Belgelerde bu soruya yanıt verecek bilgi bulunmuyor." der. Reasoning
kapalı çalışır. Çalışmanın ana model kartı [yz-banka-fine-tuning-2026-lora](https://huggingface.co/ccb-ai-solutions/yz-banka-fine-tuning-2026-lora).

Hazırlayan: Burçin Saraç (CCB AI Solutions) · Sürüm 1.0.0 · DOI [10.5281/zenodo.24786451](https://doi.org/10.5281/zenodo.24786451) · Çalışmanın raporu, eğitim ayarları ve soru başına sonuçlar [GitHub'da](https://github.com/ccb-ai-solutions/yz-banka-fine-tuning-2026) · [English summary](#english-summary)

## Sonuçlar

Bu sürüm 3 Aralık'ta aynı 695 test sorusunu cevapladı ve aynı gün yeniden çalıştırılan adapter'la karşılaştırıldı (kod
kontrolleri). Merged model adapter'la aynı puanı aldı.

| Sürüm | Çalıştığı yer | Doğru (kod kontrolleri) | Aynı gün lora-p4'e göre fark, puan (%95 CI) | Aynı sonuç | Cevap başına token |
|---|---|---:|---|---:|---:|
| lora-p4 (adapter), 3 Aralık | vLLM 0.33.0 | %93,8 | referans | — | 55 |
| Merged model (bf16) | vLLM 0.33.0 | %93,7 | −0,1 (−0,9⁠…⁠+0,6) | %99,0 | 55 |
| GGUF Q8_0 | llama.cpp v1.1.0 | %93,8 | 0,0 (−1,6⁠…⁠+1,6) | %95,7 | 55 |
| GGUF Q4_K_M | llama.cpp v1.1.0 | %93,7 | −0,1 (−1,9⁠…⁠+1,6) | %94,7 | 56 |

Aynı adapter'ın 29 Kasım koşusu %94,5 almıştı; iki koşu arasındaki 0,7 puanlık fark, tek bir koşunun sonucunun ne
kadar oynayabileceğini gösteriyor.

Aşağıdaki sonuçlar lora-p4 adapter'ına ait. Her model aynı soruları aynı 8 chunk ve aynı ayarlarla
cevapladı (temperature 0,6, top_p 0,95, soru başına sabit seed). Judge olarak kullanılan Claude Opus 5.5 cevapları,
hangi modelin yazdığını bilmeden puanladı. %95 CI'lar soru bazında eşleştirilmiş bootstrap ile hesaplandı.

| Ölçüm | Base model | lora-p4 | Fark, puan (%95 CI) |
|---|---:|---:|---|
| Judge, iki test split'i (695 soru) | %86,9 | %90,7 | +3,8 (+1,8⁠…⁠+5,9) |
| Judge, eğitimde görülen belgeler (255) | %88,6 | %93,1 | +4,5 (+1,6⁠…⁠+7,6) |
| Judge, yeni belgeler (440) | %85,9 | %89,3 | +3,4 (+0,7⁠…⁠+6,2) |
| Judge, gizli test (233 soru, bir kez) | %84,3 | %90,3 | +6,0 (+2,1⁠…⁠+9,9) |
| Kod kontrolleri, iki test split'i | %89,1 | %94,5 | +5,5 (+3,0⁠…⁠+8,1) |
| Dayanaksız iddia içeren cevap, test split'leri | %17 | %4 | |
| YZ Saha Testi 2026 RAG, alan dışı (100 soru) | 70,0 | 72,5 | +2,5 (−4,5⁠…⁠+9,5) |
| Türkçe dil bilgisi, seneca-trbench (120 soru) | %82,5 | %90,8 | +8,3 (+0,8⁠…⁠+15,8) |
| Genel bilgi, Global-MMLU Türkçe (288 soru) | %79,5 | %74,3 | −5,2 (−9,7⁠…⁠−0,7) |
| Cevap başına output token, test split'leri | 123 | 55 | |

Bütün tablolar, deneyler ve soru başına sonuçlar [GitHub'da](https://github.com/ccb-ai-solutions/yz-banka-fine-tuning-2026).

## Kullanım

Model, eğitimde ve değerlendirmede kullanılan system prompt ve kullanıcı mesajı biçimiyle kullanılmalı; sonuçlar bu biçimle ölçüldü. Reasoning kapalı olmalı (`enable_thinking=False`). System prompt, YZ Saha Testi 2026'nın RAG prompt'u.

```text
Sen bir kurumun iç belgeleri üzerinde çalışan bir soru-cevap asistanısın. Görevin, kullanıcının sorusunu YALNIZCA aşağıda verilen belge parçalarına dayanarak yanıtlamaktır.

Kurallar:
1. Yalnızca verilen belge parçalarındaki bilgileri kullan; genel bilgini, tahminini veya belgelerde olmayan güncel bilgileri ekleme.
2. Belgelerde yürürlükten kaldırılmış (eski) bir hüküm ile güncel hüküm birlikte yer alıyorsa güncel hükmü esas al.
3. Soru yanlış bir varsayım içeriyorsa, belgelere dayanarak bu varsayımı düzelt.
4. Yanıtta kullandığın her bilgi için ilgili parçanın etiketini köşeli parantez içinde kaynak olarak göster, örneğin [K2] veya [K1][K4].
5. Belgeler soruyu yanıtlamak için yeterli bilgi içermiyorsa, başka hiçbir şey eklemeden yalnızca şu cümleyi yaz: Belgelerde bu soruya yanıt verecek bilgi bulunmuyor.
6. Yanıtı Türkçe, açık ve kısa (en fazla 120 kelime) yaz.
```

Kullanıcı mesajında önce `Belgeler:` başlığı ve `[K1]`, `[K2]` … etiketli chunk'lar, en sonda da `Soru:` ile soru yer alır.

```text
Belgeler:

[K1] <belge adı (sürüm, yürürlük tarihi)> — <bölüm>
<chunk metni>

[K2] …

Soru: <soru>
```

### vLLM

```bash
vllm serve ccb-ai-solutions/yz-banka-fine-tuning-2026-merged --served-model-name yz-banka --max-model-len 16384
```

İstekler [lora-p4 kartındaki](https://huggingface.co/ccb-ai-solutions/yz-banka-fine-tuning-2026-lora) örnekle aynı biçimde gönderilir (model adı `yz-banka`, `enable_thinking`
kapalı).

### Transformers

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

name = "ccb-ai-solutions/yz-banka-fine-tuning-2026-merged"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name, dtype="bfloat16", device_map="auto")
prompt = tok.apply_chat_template(messages, add_generation_prompt=True, tokenize=False, enable_thinking=False)
inputs = tok(prompt, return_tensors="pt").to(model.device)
out = model.generate(**inputs, max_new_tokens=512, do_sample=True, temperature=0.6, top_p=0.95)
print(tok.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True))
```

`messages`, system prompt ile kullanıcı mesajından oluşan listedir ([lora-p4 kartındaki](https://huggingface.co/ccb-ai-solutions/yz-banka-fine-tuning-2026-lora) örnekteki gibi).

### Nasıl üretildi

lora-p4'ün 128 matris çifti Qwen3.5-9B'ye W + 2·B·A formülüyle float32'de eklendi ve sonuç bf16 olarak kaydedildi.
Base modelin checkpoint düzeni (4 safetensors shard, toplam 19,3 GB), config, tokenizer ve chat template olduğu gibi
korundu; vision bölümü değişmeden kopyalandı. Kontrol olarak 6 validation prompt'unda merged model, base + adapter ile
aynı sonraki token'ı seçti.

## Eğitim

- Base model Qwen3.5-9B (bf16); LoRA rank 16, alpha 32, dropout 0; target modules q, k, v, o, gate, up, down. Bu adlar
  32 katmanın MLP'sine ve 8 full attention katmanının attention projeksiyonlarına denk geliyor; 24 linear attention
  katmanı uyarlanmadı. Eğitilen parametre sayısı 29,1 milyon.
- Veri olarak [veri setinin](https://huggingface.co/datasets/ccb-ai-solutions/yz-banka-fine-tuning-2026) train split'inden 2.784 örnek kullanıldı (`in_lora_p4`); bunların %5'i refusal.
- Loss yalnızca cevap token'larında hesaplandı ve her örnek eşit ağırlıkta. Learning rate 2e-4, adım başına 8 örnek,
  1 epoch ve en fazla 4.096 token; eğitim tek NVIDIA RTX PRO 6000 Blackwell (96 GB) üzerinde 29,6 dakika sürdü.
- Bütün ayarlar GitHub'daki `recipe/lora-p4.yaml` dosyasında.

## Sınırlar

- Veri sentetik. Belgeler kurgusal ve bir dil modeli tarafından yazıldı; soruları ve hedef cevapları da bir dil modeli
  yazdı. Gerçek kurum belgeleri daha zor olabilir.
- Değerlendirmede her soruya hazır 8 chunk verildi; uçtan uca bir retrieval pipeline'ı ölçülmedi.
- Judge bir dil modeli (Claude Opus 5.5) ve kod kontrolleri sözcük düzeyinde çalışıyor.
- Model hâlâ bazı cevaplanabilir soruları reddediyor (test split'lerinde 6, base model 3). Kısmen cevaplanabilir
  sorularda base modele göre bir kazanç görülmedi ve başka alanlara genelleme gösterilemedi.
- Her ayar bir kez eğitildi; LoRA rank'ı ve target modules taranmadı.
- Model yalnızca Türkçe banka ve şirket iç belgeleri için eğitildi. Hukuki danışmanlık için değerlendirilmedi;
  cevapları kaynak belgeyle birlikte okunmalı.
- Genel bilgi sorularında base modelin gerisinde (Global-MMLU Türkçe, 288 soru; base model %79,5, adapter %74,3; fark
  −5,2 puan, %95 CI −9,7…−0,7). Önerilen kurulumda base model ve adapter birlikte hazır tutulur; genel sorular base
  modele, banka belgelerine dayalı sorular adapter'a gider.

## Lisans

Apache-2.0. Base model [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B) (Qwen Team, Alibaba Cloud) de Apache-2.0
lisanslı. Eğitim verisi CC BY 4.0; verinin üretiminde kullanılan modeller ve lisansları veri setinin kartında.

## Açıklama

- Bu çalışma CCB AI Solutions'ın kendi kaynaklarıyla yapıldı. Hiçbir model sağlayıcısı ya da platformla ücretli iş
  birliği yok ve hiçbir platform sonuçları yayından önce görmedi.
- Kod, analizler, belgeler ve görseller Claude (Anthropic) yardımıyla hazırlandı; çalışma tasarımı, kararlar ve elle
  kontroller Burçin Saraç'a ait. Eğitim verisini bu kartta adı geçen açık modeller üretti; Claude eğitim verisi
  yazmadı ve seçmedi, yalnızca test cevaplarını kör olarak puanlayan judge olarak kullanıldı.
- Bir hata görürseniz lütfen GitHub'da bir issue açın; düzeltmeler tarihiyle CHANGELOG'a yazılır ve yeni bir sürümle
  yayımlanır.

## Atıf

```bibtex
@misc{sarac2026yzbanka,
  author    = {Saraç, Burçin},
  title     = {{Türkçe banka belgelerinde RAG için LoRA fine-tuning (YZ Banka Fine-Tuning 2026)}},
  year      = {2026},
  version   = {1.0.0},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24786451},
  url       = {https://github.com/ccb-ai-solutions/yz-banka-fine-tuning-2026},
  note      = {Veri seti: https://huggingface.co/datasets/ccb-ai-solutions/yz-banka-fine-tuning-2026; model: https://huggingface.co/ccb-ai-solutions/yz-banka-fine-tuning-2026-lora}
}
```

İletişim: Burçin Saraç (https://www.linkedin.com/in/burcin-sarac/) · ccb-ai.com

---

## English summary

lora-p4 merged into Qwen3.5-9B (bf16) that answers Turkish banking and corporate questions only
from the given passages, cites them as `[Kn]` and refuses with a fixed sentence when the answer is not there, without
reasoning. Trained in about 30 minutes on 2,784 synthetic examples. A blind LLM judge (Claude Opus 5.5) scores it
90.7% against the base model's 86.9% on 695 test questions (+3.8 points, 95% CI +1.8 to +5.9) and 90.3% against
84.3% on a hidden test run once; answers holding an unsupported claim fall from 17% to 4%. No clear gain on
out-of-domain questions (YZ Saha Testi 2026 RAG: 72.5 against 70.0, CI −4.5 to +9.5). General skills are mixed: +8.3 points on seneca-trbench (Turkish language) and −5.2 on Global-MMLU Turkish (knowledge), so keep the base model for general questions and use this model for banking documents, side by side. On the 695 test questions the merged model scores 93.7% against 93.8% for the adapter run the same day. Use the
system prompt above with thinking off. Licence: Apache-2.0. The code, analyses, documents and charts were prepared with the help of Claude (Anthropic); the study design, decisions and manual checks are Burçin Saraç's. The training data was generated by the open models named above; Claude neither wrote nor selected training data and served only as the blind judge of test answers.
