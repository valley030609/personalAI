<script setup lang="ts">
import { ref } from 'vue'
import axios from 'axios'

const message = ref('')
const messages = ref<any[]>([])

const send = async () => {
  if (!message.value.trim()) return

  const userMsg = message.value

  messages.value.push({
    role: 'user',
    content: userMsg
  })

  message.value = ''

  try {
    const res = await axios.post(
      'http://127.0.0.1:8000/chat',
      {
        message: userMsg
      }
    )

    messages.value.push({
      role: 'assistant',
      content: res.data.answer
    })
  } catch (e) {
    console.error(e)

    messages.value.push({
      role: 'assistant',
      content: '请求失败'
    })
  }
}
</script>

<template>
  <div class="container">
    <h1>Valley AI</h1>

    <div class="chat">
      <div
        v-for="(msg,index) in messages"
        :key="index"
        class="message"
      >
        <b>
          {{ msg.role === 'user' ? '我' : 'Valley' }}
        </b>

        <div>
          {{ msg.content }}
        </div>
      </div>
    </div>

    <div class="input-area">
      <input
        v-model="message"
        @keyup.enter="send"
        placeholder="输入内容..."
      />

      <button @click="send">
        发送
      </button>
    </div>
  </div>
</template>

<style>
.container {
  width: 800px;
  margin: 40px auto;
}

.chat {
  height: 600px;
  overflow-y: auto;
  border: 1px solid #ddd;
  padding: 20px;
}

.message {
  margin-bottom: 16px;
}

.input-area {
  display: flex;
  margin-top: 20px;
}

input {
  flex: 1;
  padding: 10px;
}

button {
  width: 100px;
}
</style>