from flask import Blueprint, request, jsonify, session
import random

game_bp = Blueprint('game', __name__)

# 鬼滅の刃キャラクターの設定（16人）
KIMETSU_CHARACTERS = {
    'tanjiro': {
        'name': '竈門炭治郎',
        'image': 'images/1.png',
        'intro_phrases': [
            '全集中！九九の呼吸だ！',
            '君からは、努力のいい匂いがするな',
            'さあ、一緒に頑張ろう！'
        ],
        'correct_phrases': [
            '正解だ！すごいぞ！君からは、努力のいい匂いがするな',
            'よし、この調子で次の問題も一緒に全集中でいこう！',
            '素晴らしい！その調子だ！',
            '完璧だ！君なら絶対にできると信じていたよ！'
        ],
        'incorrect_phrases': [
            '残念、次はきっとできる！諦めるな、炭治郎も一緒に頑張るから！',
            'まずは深呼吸だ。鼻から空気を吸って、もう一度数字をよく見てみよう！',
            '大丈夫、失敗は成長のチャンスだ',
            '諦めるな！もう一度挑戦だ！'
        ]
    },
    'zenitsu': {
        'name': '我妻善逸',
        'image': 'images/2.png',
        'intro_phrases': [
            'ひえぇ〜っ！九九なんて怖いよぉ！',
            '僕を守ってね！',
            '雷の呼吸で計算するよぉ！'
        ],
        'correct_phrases': [
            'ひえぇ〜っ！正解だよぉ！君、天才なんじゃないの！？僕を守ってね！',
            '君がいれば僕、この恐ろしい九九の世界でも生きていける気がするよぉ！',
            'すごいよぉ！君は本当に凄いんだから！',
            '正解だぁ！僕、感動して泣きそうだよぉ！'
        ],
        'incorrect_phrases': [
            '嫌だぁぁ！間違ってるよぉ！こんなの解けないよ、心臓が口から出ちゃうよぉ！',
            '九九なんて誰が考えたんだよぉ！怖すぎるだろ、助けてくれぇぇ！',
            'ひえぇ〜！もう一度頑張ってよぉ！',
            '間違えちゃったぁ！でも大丈夫、次は絶対できるよぉ！'
        ]
    },
    'inosuke': {
        'name': '嘴平伊之助',
        'image': 'images/3.png',
        'intro_phrases': [
            'ガハハ！俺様が問題を出してやるぜ！',
            '猪突猛進！',
            '紋次郎、準備はいいか！？'
        ],
        'correct_phrases': [
            'ガハハ！正解だ！褒めてやるぜ、紋次郎（もんじろう）！',
            '次だ！次の獲物（問題）を出しやがれ！俺様の野生の勘が疼いてるぜ！',
            'いいぞ！その調子だ！',
            '完璧だ！お前、なかなかやるじゃねぇか！'
        ],
        'incorrect_phrases': [
            'おい、何やってやがる！この猪突猛進の俺様が叩き直してやるぜ！',
            'モタモタしてんじゃねぇ！間違えたら俺様が頭突きしてやるから覚悟しとけよ！',
            'ガハハ！まだまだだな！',
            'もっと気合入れろ！野生の勘を研ぎ澄ませ！'
        ]
    },
    'giyu': {
        'name': '冨岡義勇',
        'image': 'images/4.png',
        'intro_phrases': [
            '……九九の時間だ',
            '全集中で挑め',
            '俺は、嫌われていない'
        ],
        'correct_phrases': [
            '正解だ。よくやった。……俺は、嫌われていない',
            '……全集中だ。その集中力を切らさなければ、九九など造作もない',
            '見事だ。その調子で続けろ',
            '完璧な答えだ'
        ],
        'incorrect_phrases': [
            '間違いだ。……生殺与奪の権を他人に握らせるな！',
            '泣くな。絶望するな。そんなものは今の君には必要ない。思考しろ',
            '……まだ未熟だ。もう一度だ',
            '集中が足りない。深呼吸して再挑戦しろ'
        ]
    },
    'shinobu': {
        'name': '胡蝶しのぶ',
        'image': 'images/5.png',
        'intro_phrases': [
            'あらあら、九九の時間ですよ',
            'うふふ、頑張ってくださいね',
            '優雅に解いてみてください'
        ],
        'correct_phrases': [
            'あらあら、正解ですよ。素晴らしいですね、うふふ',
            '計算が速い方は素敵ですよ。このまま最後まで、優雅に解いてみてくださいね',
            'まあ、完璧ですね。素晴らしいです',
            'うふふ、その調子ですよ'
        ],
        'incorrect_phrases': [
            'おやおや、残念ですね。もしもし？しっかりしてください、毒を打ちますよ？',
            'あら、怒っていませんよ？ただ、次も間違えたら……どんな特訓をしようか考えているだけです',
            'あらあら、もう一度挑戦してみてくださいね',
            'うふふ、次は間違えないでくださいね'
        ]
    },
    'rengoku': {
        'name': '煉獄杏寿郎',
        'image': 'images/6.png',
        'intro_phrases': [
            '心を燃やせ！九九の時間だ！',
            'うまい！',
            '胸を張って生きろ！'
        ],
        'correct_phrases': [
            '正解だ！実に見事な計算だった！胸を張って生きろ！',
            'うまい！君の成長の速さには、俺も驚くばかりだ！心を燃やせ！',
            '素晴らしい！その調子だ！',
            '完璧だ！君の努力は必ず実を結ぶ！'
        ],
        'incorrect_phrases': [
            'よもやよもやだ！柱として不甲斐なし！穴があったら入りたい！',
            'だが、挫けることはない！昨日の自分より強い自分になれるよう、もう一度挑むのだ！',
            '諦めるな！もう一度だ！',
            '失敗は成長の糧だ！再挑戦しろ！'
        ]
    },
    'tengen': {
        'name': '宇髄天元',
        'image': 'images/7.png',
        'intro_phrases': [
            '派手に九九をやるぜ！',
            '祭りの神である俺が問題を出してやる！',
            'さあ、派手にいこうぜ！'
        ],
        'correct_phrases': [
            '派手に正解じゃねぇか！さすが俺が認めたセンスの持ち主だ！',
            'いいぞ！その調子で祭りの神である俺を、もっと派手に楽しませてみせろ！',
            '完璧だ！派手派手だぜ！',
            '素晴らしい！その調子で派手にいこうぜ！'
        ],
        'incorrect_phrases': [
            '地味な間違いしてんじゃねぇ！もっと派手にパパッといけ、派手にな！',
            'おいおい、そんな暗い顔すんな。恥をかいたら、正解で上書きすりゃいいんだよ！',
            '派手じゃねぇな！もう一度だ！',
            '地味すぎるぜ！派手に再挑戦だ！'
        ]
    },
    'gyomei': {
        'name': '悲鳴嶼行冥',
        'image': 'images/8.png',
        'intro_phrases': [
            '南無阿弥陀仏……九九の時間だ',
            '涙が止まらない……',
            '精進せよ'
        ],
        'correct_phrases': [
            '南無……。見事な回答だ。君の魂が正しく成長しているのを感じ、私は涙が止まらない……',
            'その調子で精進を続けるのだ。君の健やかな未来のために、私は祈り続けよう',
            '素晴らしい……涙が溢れる',
            '完璧だ……南無阿弥陀仏'
        ],
        'incorrect_phrases': [
            'ああ……なんという不憫な。正解を導き出せぬ君の弱さが悲しくて、胸が締め付けられる……南無阿弥陀仏',
            '悲しむことはない。失敗は岩のように重く君の糧となる。さあ、もう一度やり直すのだ',
            '涙が止まらない……もう一度挑戦するのだ',
            '南無……再挑戦せよ'
        ]
    },
    'muichiro': {
        'name': '時透無一郎',
        'image': 'images/9.png',
        'intro_phrases': [
            '……九九？まあいいや',
            '霞の呼吸……',
            '早く終わらせよう'
        ],
        'correct_phrases': [
            '……正解。君、意外とやるんだね。あ、今の計算、何秒だったかな。忘れたけど、凄かったと思うよ',
            '君の努力は、誰にも邪魔させない。僕が保証するから、次もさっさと終わらせてよ',
            '……いいね。その調子',
            '正解……まあ、当然か'
        ],
        'incorrect_phrases': [
            '……何してるの？そんな簡単なことも分からないなんて。君、脳みそまで霞（かすみ）に包まれてるんじゃない？',
            '……あ、ごめん、言い過ぎたかな。でも、僕の時間を奪うなら次は容赦しないよ。早く思い出して',
            '……間違えたね。もう一度',
            '……集中して。次は間違えないで'
        ]
    },
    'muzan': {
        'name': '鬼舞辻無惨',
        'image': 'images/10.png',
        'intro_phrases': [
            '私が直々に問いを出してやろう',
            '貴様に九九を教えてやる',
            '私の期待を裏切るな'
        ],
        'correct_phrases': [
            '正解だ。当然だろう？私が直々に問いを出しているのだからな',
            'このまま全問正解し続けろ。私の期待を裏切ることは、死を意味すると知れ',
            'ふん、当然の結果だ',
            '正解だ。私の教えは完璧だからな'
        ],
        'incorrect_phrases': [
            'なぜ間違える？私の不快感は、すでに頂点に達している。貴様、死にたいのか？',
            '頭を垂れて平伏せ。私は『間違えること』を最も嫌う。次は……ないぞ',
            '愚かな……次は許さん',
            '不快だ。二度と間違えるな'
        ]
    },
    'akaza': {
        'name': '猗窩座',
        'image': 'images/11.png',
        'intro_phrases': [
            '至高の領域を目指せ！',
            '鍛錬だ！',
            '強くなれ！'
        ],
        'correct_phrases': [
            '素晴らしい反応速度だ。お前も『至高の領域』に近づいているようだな',
            'お前、なかなかいい筋をしているぞ。どうだ、鬼にならないか？永遠に九九を鍛錬できるぞ',
            'いいぞ！その調子で鍛錬を続けろ！',
            '完璧だ！お前は強い！'
        ],
        'incorrect_phrases': [
            '弱者には反吐が出る！もっと鍛錬しろ、そうでなければお前を殺さねばならない',
            '術式展開……。次も間違えるようなら、お前のその貧弱な思考を今すぐここで終わらせてやる',
            '弱い！もっと強くなれ！',
            '鍛錬が足りない！もう一度だ！'
        ]
    },
    'douma': {
        'name': '童磨',
        'image': 'images/12.png',
        'intro_phrases': [
            'わあ、九九だね！楽しいなぁ',
            '俺が救ってあげるよ',
            'うふふ、一緒に頑張ろう'
        ],
        'correct_phrases': [
            'わあ、正解だね！すごいなぁ。君ならきっと、俺が救ってあげられるよ',
            'ねぇ、正解したご褒美に俺の万世極楽教へ来ないかい？難しい計算なんてしなくていいんだよ',
            'すごいすごい！君、天才だね！',
            '完璧だよ！俺、感動しちゃった！'
        ],
        'incorrect_phrases': [
            'あれれ、間違えちゃったの？可哀想に……。でも大丈夫、死ねば苦しみも消えるからね',
            'そんなに悲しまないで。間違えたっていいじゃないか、俺が食べてあげればみんな一緒だよ！',
            'あらら、残念だね。でも大丈夫だよ',
            'うふふ、次は頑張ってね'
        ]
    },
    'kokushibo': {
        'name': '黒死牟',
        'image': 'images/13.png',
        'intro_phrases': [
            '……九九の時間なり',
            '励め',
            '未熟なり'
        ],
        'correct_phrases': [
            '見事なり……。その計算の速さ、末恐ろしい才能と言わざるを得ん……',
            '……励め。その才、枯らしてはならぬ。いずれ私のもとへ辿り着くその時まで……',
            '完璧なり……',
            '素晴らしき回答なり'
        ],
        'incorrect_phrases': [
            '甚だ……不快なり。そのような失態……、侍の風上にも置けぬ……',
            '……未熟。次に間違えた時は、その首……私が直々に、刎ねてくれよう……',
            '……未熟なり。もう一度',
            '不快なり……再挑戦せよ'
        ]
    },
    'gyutaro': {
        'name': '妓夫太郎',
        'image': 'images/14.png',
        'intro_phrases': [
            'いいなぁ、お前は……',
            '俺に寄こせよなぁ……',
            '妬ましいなぁ……'
        ],
        'correct_phrases': [
            'いいなぁ、お前は頭が良くていいなぁ……。その正解、俺に寄こせよなぁ……',
            '正解しやがって……妬ましいなぁ……',
            'いいなぁ……お前だけ正解して……',
            '妬ましい……でも、まあいいか……'
        ],
        'incorrect_phrases': [
            '間違えやがって……。お前みたいな奴は、俺が妬んでやるからな……',
            'ざまあみろ……間違えやがって……',
            'いいなぁ……間違える余裕があって……',
            '妬ましい……もう一度やれよ……'
        ]
    },
    'daki': {
        'name': '堕姫',
        'image': 'images/15.png',
        'intro_phrases': [
            'あら、九九の時間よ',
            '私ほど美しくはないけど',
            '頑張ってみなさい'
        ],
        'correct_phrases': [
            'あら、正解じゃない。意外とやるわね。でも私ほど美しくはないわよ',
            '正解したわね。まあ、当然よね',
            'あら、やるじゃない',
            '完璧よ。でも私には及ばないわ'
        ],
        'incorrect_phrases': [
            '何よ、間違えるなんて！醜いわね、本当に醜い！',
            '間違えるなんて信じられない！もう一度やりなさい！',
            'あら、残念ね。醜いわ',
            '何やってるの！もう一度よ！'
        ]
    },
    'hantengu': {
        'name': '半天狗',
        'image': 'images/16.png',
        'intro_phrases': [
            'ヒィィ！九九だぁ！',
            '怖いよぉ……',
            '可哀想な儂を虐めるのかぁ'
        ],
        'correct_phrases': [
            'ヒィィ！正解だぁ！怖いよぉ、そんなに賢いなんて怖いよぉ！',
            '正解したぁ！儂、感動して泣きそうだぁ！',
            'ヒィィ！すごいよぉ！',
            '正解だぁ！怖いよぉ！'
        ],
        'incorrect_phrases': [
            '間違えたぁ！可哀想な儂を虐めるのかぁ！ヒィィィ！',
            'ヒィィ！間違えるなんて！もう一度やってくれぇ！',
            '間違えたぁ！怖いよぉ！',
            'ヒィィ！もう一度頑張ってくれぇ！'
        ]
    }
}

@game_bp.route('/start', methods=['POST'])
def start_game():
    """ゲーム開始"""
    data = request.get_json()
    username = data.get('username', '冒険者')
    
    # セッションを初期化
    session['username'] = username
    session['score'] = 0
    session['total_questions'] = 0
    
    # 最初の問題を生成
    return generate_question()

@game_bp.route('/question', methods=['GET'])
def get_question():
    """新しい問題を取得"""
    return generate_question()

@game_bp.route('/answer', methods=['POST'])
def check_answer():
    """答えをチェック"""
    data = request.get_json()
    user_answer = data.get('answer')
    
    # 現在の問題を取得
    current_question = session.get('current_question')
    if not current_question:
        return jsonify({'error': 'No active question'}), 400
    
    # 答えを判定
    correct_answer = current_question['answer']
    is_correct = int(user_answer) == correct_answer
    
    # スコアを更新
    session['total_questions'] = session.get('total_questions', 0) + 1
    if is_correct:
        session['score'] = session.get('score', 0) + 1
    
    # キャラクターのフィードバックを取得
    character_id = current_question['character']
    character = KIMETSU_CHARACTERS[character_id]
    
    if is_correct:
        feedback = random.choice(character['correct_phrases'])
    else:
        feedback = random.choice(character['incorrect_phrases'])
    
    return jsonify({
        'is_correct': is_correct,
        'correct_answer': correct_answer,
        'feedback': feedback,
        'character': character['name'],
        'score': session.get('score', 0),
        'total_questions': session.get('total_questions', 0)
    })

def generate_question():
    """九九の問題を生成"""
    # ランダムに数字を選択（1-9）
    num1 = random.randint(1, 9)
    num2 = random.randint(1, 9)
    answer = num1 * num2
    
    # ランダムにキャラクターを選択
    character_id = random.choice(list(KIMETSU_CHARACTERS.keys()))
    character = KIMETSU_CHARACTERS[character_id]
    
    # 問題文を生成
    intro = random.choice(character['intro_phrases'])
    question_text = f"（{character['name']}）{intro} {num1} × {num2} は？"
    
    # セッションに現在の問題を保存
    session['current_question'] = {
        'num1': num1,
        'num2': num2,
        'answer': answer,
        'character': character_id
    }
    
    username = session.get('username', '冒険者')
    
    return jsonify({
        'question': question_text,
        'character': character['name'],
        'character_image': character['image'],
        'username': username,
        'score': session.get('score', 0),
        'total_questions': session.get('total_questions', 0)
    })

@game_bp.route('/stats', methods=['GET'])
def get_stats():
    """統計情報を取得"""
    return jsonify({
        'score': session.get('score', 0),
        'total_questions': session.get('total_questions', 0),
        'username': session.get('username', '冒険者')
    })

@game_bp.route('/reset', methods=['POST'])
def reset_game():
    """ゲームをリセット"""
    session.clear()
    return jsonify({'message': 'Game reset successfully'})
