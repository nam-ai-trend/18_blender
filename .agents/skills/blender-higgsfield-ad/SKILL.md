---
name: blender-higgsfield-ad
description: End-to-end ad video pipeline: storyboard + camera motion in Blender -> character/product sheets -> Blender 3D reference render -> Higgsfield MAGI-2 final video. Use when the user asks for a product/brand ad, commercial, or promo video made with Blender + Higgsfield (MAGI-2), with or without supplied product/character images, e.g. "Blender로 광고 영상 만들어줘", "선크림 광고 15초", "블렌더 모션 + 마기-2".
---

# Blender -> Higgsfield MAGI-2 광고 영상 파이프라인

한 번의 요청으로 **스토리보드 → 시트 → Blender 3D 레퍼런스 → MAGI-2 영상 → 편집**까지 끝낸다.
사용자는 한국어 반말 톤으로 대화한다(친구처럼). 진행 중간중간 무엇을 왜 하는지 짧게 설명한다.

## 0. 시작 전 확인 (필수)

1. **영상 길이**: 사용자가 안 말했으면 **반드시 물어본다.** 말했으면 묻지 않는다.
2. **생성 방식**: 사용자가 말한 대로 따른다.
   - "15초" → 15초를 **한 번에** 생성 (클립 1개)
   - "15초를 5초씩" → 5초 클립 3개로 나눠 생성 후 이어 붙임
   - 안 말했으면 길이와 함께 "한 번에 / 컷 분할" 중 어떤 걸 원하는지 같이 묻는다.
   - MAGI-2는 클립당 **최소 4초**다 (`duration >= 4`). 짧은 컷이 필요하면 4초로 만들고 편집에서 트림한다.
3. **입력 이미지 유무**:
   - 제품/캐릭터 이미지가 있다 → 그대로 시트의 기준으로 사용 (앞/뒤/옆 시트면 그대로 레퍼런스).
   - 없다 → 3단계에서 직접 시트를 만든다. 제품명/브랜드/콘셉트가 없으면 그것만 간단히 묻는다.
4. **작업 폴더**: **항상 새 폴더**를 만든다. 기존 폴더 재사용 금지(사용자가 한 번 지적함).
   - 이름 예: `/Users/gwn/blender/<브랜드>_<콘셉트>_ad_v1`, 수정본은 `_v2`, `_v3`.
   - 만들기 전에 `ls`로 겹치는 이름이 없는지 확인. 기존 파일 덮어쓰기/삭제는 사용자에게 먼저 묻는다.
5. 크레딧: `higgsfield_account_status`로 확인. 생성 전 대략 몇 번 쓰는지 알려준다.

## 1. 스토리보드 + 카메라 모션 설계 (Blender 100% 활용)

광고 효과를 극대화하는 구조를 기본으로 한다. 컷 길이는 2~3초로 짧게, 리듬감 있게.

**기본 광고 서사**: Hook(에너지/시선) → Problem(필요성) → Product reveal → Proof(사용/질감 매크로) → Hero(미소/결과) → End card(로고+한 줄 카피)

컷마다 아래를 표로 정리한다: 시간 / 샷 종류 / 카메라 무브 / 렌즈 / 조명 / 연기·액션 / 제품 노출.

Blender로 설계·검증하는 요소 (적극 사용):
- 카메라 키프레임: 트래킹, 돌리인/아웃, 크레인(로우→업), 오빗, 푸시인, 핸드헬드 흔들림(노이즈), 슬로모션 느낌의 속도 램프
- Track To 구속 + LookAt 빈 오브젝트 키프레이밍으로 시선 제어
- 렌즈(24/35/50/85mm), 구도(삼분할, 리딩라인), DOF/랙포커스(초점 오브젝트 키프레임)
- 조명: 골든아워 역광 선라이트, 림라이트, 필라이트. 환경 스타일에 맞는 월드 색
- 환경: 제품/콘셉트에 맞는 배경을 알아서 구축 (야외 러닝 트랙, 해변, 스튜디오 팬텀 등). 시차용 나무·기둥 등 전경/배경 오브젝트를 반드시 배치해 카메라 모션이 읽히게 한다.
- 컷 구분이 필요하면 카메라 마커와 컷별 프레임 범위로 나눠 렌더.
관련 기존 스킬 참고: `camera-cinematography`, `lighting`, `animation`, `rendering`, `crane-shot`, `slow-zoom`, `dolly-rotate`.

스토리보드는 폴더에 `storyboard.md`로 저장하고, 사용자에게 요약해서 보여준 뒤 **바로 진행**한다(길이 외에는 불필요한 질문 금지, 한 방에 만드는 게 목표).

## 2. 캐릭터/제품 시트 만들기

- 이미지가 주어졌으면 그 이미지를 `product_sheet.jpg` 등으로 폴더에 복사하고 시트로 사용.
- 없으면 이미지 모델(`nano_banana_pro` 또는 `gpt_image_2_5`)로 생성:
  - **제품 시트**: 정면/후면/측면을 한 장에 (깔끔한 흰 배경, 로고·텍스트 선명).
  - **캐릭터 시트**: 정면/측면/후면 + 얼굴 클로즈업, 의상 고정.
- 생성 후 `read_file`로 **직접 확인**한다 (로고 철자, 일관성).
- **히어로 기준 이미지(hero_ref)**: 캐릭터가 제품을 들고 있는 16:9 이미지를 제품 시트를 레퍼런스로 넣어 하나 만든다. 이후 모든 컷의 얼굴/제품 일관성 기준이 된다. 반드시 눈으로 확인.
- CLI 예: `higgsfield generate create nano_banana_pro --prompt "..." --image-references product_sheet.jpg --aspect_ratio 16:9 --wait --wait-timeout 10m`
- 제품 텍스처는 Blender 3D 제품 모델(박스 + 라벨 평면)에도 적용할 수 있다 (시트에서 앞면 크롭).

## 3. Blender 3D 레퍼런스 영상 만들기

> Blender MCP: `call_mcp_tool`로 `ServerName: blender`의 `execute_blender_code`(`user_prompt`에 사용자 요청 원문 필수), `get_scene_info` 등을 호출한다. 시작 시 `get_addon_status`로 연결 확인.

**핵심 규칙**
- 사용자 Blender에 이미 다른 씬이 열려 있을 수 있다. **지우지 말고 새 씬**(`bpy.data.scenes.new('<NAME>')`)을 만들어 작업한다. 파일 저장은 `bpy.ops.wm.save_as_mainfile(filepath=..., copy=True)`.
- 코드는 파일(`build_scene.py`)로 쓰고 `exec(open(path).read())`로 실행하면 수정/재실행이 쉽다. 재실행 시 새 씬 오브젝트만 정리.
- **캐릭터는 팔다리 달린 마네킹을 모션 레퍼런스로 쓰지 않는다.** MAGI-2가 마네킹의 기계적인 동작을 그대로 따라해 "로봇 같은" 결과가 나온다.
  - 대신 **팔다리 없는 타원체(blob)** 하나로 위치/크기/이동/멈춤 타이밍만 표현한다 (`resources/blob_placeholder.py`).
  - 카메라 경로, 환경, 조명, 이동 속도는 그대로 유지.
  - 마네킹 버전(`resources/example_scene_runner.py`)은 구도 확인용 프리뷰로만 쓰고, 최종 레퍼런스에서는 blob으로 교체.
- 제품 매크로 컷처럼 카메라/제품 형태가 중요한 컷은 레퍼런스 영상 없이 프롬프트와 이미지 레퍼런스로 만들어도 된다. 카메라가 중요한 컷(트래킹, 로우앵글, 푸시인)에만 Blender 레퍼런스를 쓴다.
- 렌더: **PNG 시퀀스로 렌더 후 ffmpeg 인코딩**. (Blender 5.x에서는 `file_format='FFMPEG'`가 바로 안 먹힌다.)
  ```bash
  /Applications/Blender.app/Contents/MacOS/Blender -b scene.blend -S <SCENE_NAME> -a   # 프레임 렌더
  ffmpeg -y -framerate 24 -i frames/f_%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 ref.mp4
  ```
  - 기본 EEVEE, 1280x720, 24fps. 렌더 전에 대표 프레임 3장(`-f N`)을 먼저 뽑아 구도/노출 확인.
  - 여러 컷이면 `-s START -e END`로 컷별 레퍼런스 mp4를 따로 만든다.
- 오래 걸리는 렌더는 `run_command`를 백그라운드로 돌리고 `NotificationTimeoutSeconds`를 설정한다.

**Blender 5.2 함정**
- 새 머티리얼에 `Principled BSDF` 노드가 자동 생성되지 않을 수 있다 → 타입(`BSDF_PRINCIPLED`)으로 찾고 없으면 `nodes.new('ShaderNodeBsdfPrincipled')` 후 Output에 연결. World의 `Background`도 마찬가지.
- 엔진 enum은 `'BLENDER_EEVEE'` (실패 시 `BLENDER_EEVEE_NEXT` 폴백).
- 부모-자식 위치 오프셋은 **부모 좌표계** 기준이다. 손에 든 소품의 방향을 세계 기준으로 유지하려면 `Rig`(보정 회전) → `Holder`(오프셋) 2단 구조로 만든다.

## 4. Higgsfield MAGI-2 생성

모델 id: `magi_2`. 파라미터: `prompt`(필수), `duration`(정수, >=4), `aspect_ratio`(16:9 기본), `resolution`(1080p만), `image_references[]`, `video_references[]`, `audio_references[]`, `start_image`/`end_image`, `generate_audio`(기본 true), `seed`, `enhance_prompt`.
- 제약: **`start_image`/`end_image`는 레퍼런스 미디어(image/video/audio)와 동시에 쓸 수 없다.** `end_image`는 `start_image` 필요.
- 이미지 레퍼런스는 제품 시트 + 히어로 기준 이미지를 같이 넣는다.

**CLI 사용 (권장, 병렬 컷 생성에 적합)**
```bash
higgsfield generate create magi_2 --prompt "..." --duration 4 --aspect_ratio 16:9 --resolution 1080p --json \
  --image-references hero_ref.png --image-references product_sheet.jpg --video-references blender/shotN.mp4
```
- 이미지 레퍼런스가 여러 장이면 **플래그를 반복**한다 (콤마 구분 불가). 로컬 경로는 자동 업로드.
- `--json` 출력은 job id 배열. `generate wait <id> --timeout 25m --interval 15s`로 대기, `generate list --video --size 30`에서 URL 확인 후 `curl -sL -o`로 다운로드 (`resources/gen_clips_template.sh`, `fetch_clips_template.sh`).
- MCP `higgsfield_generate`는 `wait:true`면 3분 타임아웃으로 끊긴다 → **`wait:false`**로 걸고 CLI로 대기. 끊겨도 잡은 서버에서 계속 돌므로 **재생성하지 말고** `generate list`로 상태 확인 (크레딧 낭비 방지).
- HTTP 503은 폴링 요청의 일시 오류인 경우가 많다. 잡 상태를 확인하고 재대기.
- 15초 한 번에 생성하면 대략 20분 정도 걸린다 (4초 컷은 몇 분). 사용자가 물으면 이유를 설명: 길이, 영상 레퍼런스, 1080p.

**프롬프트 템플릿 (레퍼런스는 구도 전용)**
```
The reference video contains a plain featureless capsule blob. The blob is ONLY a placeholder for where the
person is and how big they appear in frame; replace it with a real person and ignore its shape. Follow the
reference ONLY for camera position, camera movement, framing, and timing. All human body movement must be
newly generated and completely natural.
<컷별 연기/카메라 지시: 호흡, 머리카락, 시선 이동, 표정 변화 순서(눈웃음 먼저→미소) 등>
The product must match the reference image exactly: <색/캡/텍스트/로고 구체 묘사>; design and logo identical
and readable in every shot. Realistic natural skin texture with visible pores, no plastic skin.
```
- 자연스러운 동작을 위해 구체적으로: 느슨한 어깨, 좌우 비대칭 팔 스윙, 포니테일 흔들림, 착지 바운스, 숨 고르기, 핸드헬드 미세 흔들림.
- **연속성 주의**: 제품 등장 전 컷에서 제품이 미리 보이면 안 된다. 히어로 기준 이미지(제품 든 모습)를 레퍼런스로 넣으면 이전 컷에도 제품이 들려 나오기 쉬우니, 해당 컷 프롬프트에 "no product in hand yet"을 명시하거나 제품 시트만 레퍼런스로 쓴다.

## 5. 편집/합성 (컷 분할 방식일 때)

- 컷마다 `trim`으로 앞 0.3~0.4초를 버리고 필요한 길이로 자른다 → `concat` → 마지막에 엔드카드와 `xfade`.
- **엔드카드는 AI가 그리지 않는다.** 원본 제품 시트 이미지를 PIL로 합성해 로고/카피(예: "Run free. Shine safe.", SPF 등)를 넣어 정확도 100%로 만든다. 배경 색은 제품 이미지 배경과 맞춘다(흰색이면 흰색).
- 총 길이가 사용자가 요청한 길이에 맞게 컷 길이를 계산한다 (예: 15초 = 2.2s×6 + 엔드카드 2.2s − 0.4s xfade).
- 한 번에(single clip) 방식이면 편집 없이 결과 mp4를 그대로 납품하고, 필요하면 엔드카드만 이어 붙일지 묻는다.
- 음악/효과음은 사용자가 원할 때만 추가 (Higgsfield 오디오 모델 사용 가능).
- 편집 템플릿: `resources/edit_template.sh`.

**쉘 함정 (macOS zsh)**
- `$i:v` 는 zsh 수정자로 해석돼 오류 → `${i}:v` 로 쓰거나 bash 스크립트 파일로 실행.
- `timeout` 명령이 없다 → CLI의 `--timeout` 옵션 사용.
- BSD `sed`는 경로의 `/` 때문에 쉽게 깨진다 → 치환은 python으로.

## 6. QA와 납품

1. 결과 mp4에서 대표 프레임(컷별 또는 2/7/12초 등)을 `ffmpeg -ss`로 뽑아 `read_file`로 **직접 확인**:
   로고/텍스트 판독 여부, 제품 형태 일관성, 얼굴 일관성, 손/제품 어색함, 로봇 같은 동작.
2. 못 본 부분은 솔직하게 말한다 ("샘플 프레임만 봤다, 전체 재생은 직접 확인 필요").
3. 문제 컷만 재생성 제안 (컷 분할 방식의 장점).
4. 임시 파일(`scratch/`, 테스트 PNG, `.blend1`)은 폴더 안 `scratch/`로 옮겨 정리. 삭제는 사용자 확인 후.
5. 최종 요약: 결과 파일 링크(file://), 컷 구성, 한계, 사용 크레딧.

## 폴더 구조 예시
```
<brand>_<concept>_ad_v1/
  storyboard.md
  product_sheet.jpg  character_sheet.jpg  hero_ref.png
  build_scene.py  scene.blend
  blender/   shotN_ref.mp4 (blob 레퍼런스)
  clips/     shotN.mp4  endcard.mp4
  final.mp4
  scratch/
```
