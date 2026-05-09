<template>
  <div>
    <h1>Patient Registration</h1>
    <form @submit.prevent="submitForm">
      <label>Name: <input v-model="form.name" required /></label>
      <label>DOB: <input type="date" v-model="form.dob" required /></label>
      <label>Contact: <input v-model="form.contact" /></label>
      <label>Address: <input v-model="form.address" /></label>
      <label>Pregnancy Info: <input v-model="form.pregnancy_info" /></label>
      <button type="submit">Register</button>
    </form>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import axios from 'axios'

const form = reactive({
  name: '',
  dob: '',
  contact: '',
  address: '',
  pregnancy_info: ''
})

const submitForm = async () => {
  try {
    const res = await axios.post('http://localhost:8000/patients', form)
    alert('Patient created: ' + JSON.stringify(res.data))
  } catch (e) {
    console.error(e)
    alert('Error creating patient')
  }
}
</script>
