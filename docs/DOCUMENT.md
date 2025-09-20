# DiscordAPI-RawPy
Discord.pyでは使えない新しいDiscordAPIの機能をかんたんに使用するための<br>
Cogとして使えるライブラリです。

# 現在ログインしているメンバーを編集してみる
```
raw = self.bot.raw()
avatar = await raw.image_to_data_uri('avatar.png')
resp = await raw.modify_current_member('012..', avatar=avatar, nick="専属ぼっと", bio='〇〇というサーバーの専属Botです。')
print(resp)
```
成功すれば、メンバーのjsonが返ってくるはずです。