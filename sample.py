import random # 標準ライブラリの乱数モジュールを読み込む

def generate_secret(digits: int = 3) -> str:  # 指定桁数（初期値3）の正解文字列を作る関数を定義する
    """0〜9から重複しない指定桁数の数字列を生成する"""  # 関数の説明（docstring）
    pool = [str(i) for i in range(10)]  # '0'〜'9' の文字リストを作る
    return "".join(random.sample(pool, digits))  # 重複なしで digits 個選び、1つの文字列につなげて返す


def evaluate_guess(secret: str, guess: str) -> tuple[int, int]: # 正解と予想を比較して (Hit数, Blow数) を返す関数
    """数字と位置が一致するHit数、数字のみ一致するBlow数を返す""" # 関数の説明（docstring）
    hits = sum(s == g for s, g in zip(secret, guess)) # 同じ桁位置で文字が一致している数を数える
    blows = len(set(secret) & set(guess)) - hits # 両方に含まれる数字の種類数からHit数を引き、位置ズレの数を求める
    return hits, blows # Hit数とBlow数のタプルを返す


def is_valid_guess(raw: str, digits: int= 3) -> tuple[bool, str]: # 入力がルールに合うか判定する関数
    """入力値が半角数字・指定桁数・重複なしを満たすか検証する""" # 関数の説明（docstring）
    if not raw.isdigit() or len(raw) != digits:  # 半角数字でない、または桁数が違う場合
        return False, f"半角数字 {digits} 桁で入力してください（例: 123, 049）。" # 不可と案内メッセージを返す
    if len(set(raw)) != digits: # 重複する数字が含まれる場合（集合の要素数が桁数より少ない）
        return False, "同じ数字を重ねずに、異なる3つの数字を入力してください。" # 不可と案内メッセージを返す
    return True, "" # 問題なければOKと空文字を返す


def print_history(history: list[tuple[int, str, int, int]]) -> None: # これまでの予想履歴を表示する関数
    """これまでの予想履歴を表形式で表示する""" # 関数の説明（docstring）
    print("\n--- 予想履歴 ---") # 履歴の見出しを表示する
    for turn, guess, hits, blows in history: # 履歴リストから1回分ずつ取り出して展開する
        print(f"  {turn:2d}回目: {guess}  ->  {hits} Hit, {blows} Blow") # 回数・予想・Hit/Blowを整形して表示する
    print("--------------") # 区切り線を表示する


def play_round(digits: int = 3, max_attempts: int = 10) -> bool: # 1ラウンドを実行し、勝敗を真偽値で返す関数
    """1ゲームを実行し、勝ったらTrue、負けたらFalseを返す""" # 関数の説明（docstring）
    secret = generate_secret(digits) # そのラウンドの正解の数字列を生成する
    history: list[tuple[int, str, int, int]] = [] # 予想履歴を保存する空リストを用意する

    print(f"\n=== ヒット＆ブロー（{digits}桁・重複なし・最大{max_attempts}回）===") # ルール概要を表示する
    print("Hit: 数字と桁が一致 / Blow: 数字は合うが桁が違う") # 判定ルールの説明を表示する

    for attempt in range(1, max_attempts + 1): # 1回目から最大挑戦回数までループする
        while True: # 正しい入力が得られるまで繰り返す
            raw = input(f"\n[{attempt}/{max_attempts}回目] 予想（{digits}桁）: ").strip() # 入力を受け取り前後空白を除く
            ok, message = is_valid_guess(raw, digits) # 入力値を検証する
            if ok:  # 有効な入力なら
                break # 入力待ちループを抜ける
            print(message) # 無効ならエラー理由を表示して再入力させる

        hits, blows = evaluate_guess(secret, raw) # 予想と正解を比較してHit数とBlow数を計算する
        history.append((attempt, raw, hits, blows)) # 今回の結果を履歴リストの末尾に追加する
        print(f"  -> {hits} Hit, {blows} Blow") # 今回の判定結果を表示する
        print_history(history) # 最新の予想履歴一覧を表示する

        if hits == digits:  # 全桁Hit（完全一致）なら
            print(f"\n正解!  {attempt} 回目で当てました（正解: {secret}）!") # 勝利メッセージを表示する
            return True # 勝ちとして関数を終了する

    print(f"\n残念!回数切れです。正解は {secret} でした。")  # 上限回数までに当てられなかった場合の表示
    return False # 負けとして関数を終了する


def main() -> None: # ゲーム全体の戦績管理と再戦ループを行う関数
    """複数ラウンドの戦績を管理し、再戦を確認する""" # 関数の説明（docstring）
    wins = 0 # 勝利数を初期化する
    games = 0 # プレイ回数を初期化する

    while True: # ユーザーがやめるまで繰り返す
        games += 1 # プレイ回数を1増やす
        if play_round(digits=3, max_attempts=10): # 1ラウンド遊び、勝った場合
            wins += 1 # 勝利数を1増やす

        print(f"\n現在の戦績: {wins}勝 / {games}試合") # 累計戦績を表示する
        while True: # 'y' または 'n' が入力されるまで繰り返す
            again = input("もう一度遊びますか？ (y/n): ").strip().lower() # 入力を整形して小文字化する
            if again in ("y", "yes", "はい"): # 続行の入力なら
                break # 再戦確認ループを抜け、次のラウンドへ進む
            if again in ("n", "no", "いいえ"): # 終了の入力なら
                print("遊んでくれてありがとうございました！") # 終了メッセージを表示する
                return # main関数を終了してプログラムを終える
            print("'y' または 'n' で入力してください。") # それ以外の入力への案内を表示する


if __name__ == "__main__": # このファイルが直接実行されたときだけ以下を動かす
    main() # ゲームを開始する

