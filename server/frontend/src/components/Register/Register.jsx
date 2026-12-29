import React, { useState } from "react";

const Register = () => {
  const [form, setForm] = useState({ userName: "", firstName: "", lastName: "", email: "", password: "" });
  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });
  const handleRegister = async (e) => {
    e.preventDefault();
    const res = await fetch("/djangoapp/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(form),
    });
    const data = await res.json();
    if (data.status === "Authenticated") window.location.href = "/";
  };
  return (
    <div className="register-container">
      <h1>Sign-up</h1>
      <form onSubmit={handleRegister}>
        <label>Username</label>
        <input name="userName" value={form.userName} onChange={handleChange} required />
        <label>First Name</label>
        <input name="firstName" value={form.firstName} onChange={handleChange} required />
        <label>Last Name</label>
        <input name="lastName" value={form.lastName} onChange={handleChange} required />
        <label>Email</label>
        <input type="email" name="email" value={form.email} onChange={handleChange} required />
        <label>Password</label>
        <input type="password" name="password" value={form.password} onChange={handleChange} required />
        <button type="submit">Register</button>
      </form>
    </div>
  );
};
export default Register;
