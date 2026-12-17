# OmniParser на этой машине (Windows, 2026-12-17)

Проверенный рабочий стек (не обновлять вслепую):

| Пакет | Версия | Почему именно она |
|---|---|---|
| Python | 3.12 (`py -3.12`) | venv `.venv` |
| torch / torchvision | 2.6.0+cpu / 0.21.0 | torch 2.16 **удалил `torch.jit.load`**, а детектор `icon_detect_v3/model.pt` — TorchScript |
| transformers | 4.49.0 | 5.x ломает Florence-2 (native processor: `image_token`; remote code: `forced_bos_token_id`). Нужен `trust_remote_code=True` |
| numpy | 1.26.4 | как в requirements репо |
| ultralytics | 8.3.70 | как в requirements репо |
| paddleocr | 3.x | убрал аргумент `show_log` → инициализация `PaddleOCR` в `util/utils.py` под try/except (`paddle_ocr=None`; в пайплайне не используется) |

Веса: `weights/icon_detect_v3/model.pt` (HF `microsoft/OmniParser-v2.0` @ `refs/pr/37`) + `weights/icon_caption_florence/` (Florence-2-base, ~1 ГБ). easyocr-модели и Florence-2 processor докачиваются при первом запуске.

Запуск: `.venv\Scripts\python.exe test_omniparser.py <screenshot.png>` → `parsed_elements.json` (bbox в долях экрана) + `parsed_annotated.png`.
Скриншот экрана: PowerShell System.Drawing VirtualScreen (1920×1080 → ~192 элемента, ~65 c на CPU).

Скил Hermes: `omniparser` (процедура, грабли, интеграция с computer_use).
