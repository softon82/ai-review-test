import x_api_library
import ai_api_library
import database_library

def main():
    # 1. Xから「特定のキーワード」の最新ツイートを10件取得
    tweets = x_api_library.search("気になるキーワード")

    for tweet in tweets:
        # 2. AIにツイートを読ませて評価してもらう
        prompt = f"以下のツイートの有益度を10段階で評価し、理由を教えてください。\n{tweet.text}"
        evaluation = ai_api_library.ask_ai(prompt)

        # 3. もし高評価（7点以上）なら、データベースに書き込む
        if evaluation.score >= 7:
            database_library.insert(tweet.author, tweet.text, evaluation.reason)
            print("✨ 有益なツイートをDBに保存しました！")

if __name__ == "__main__":
    main()
＃test
