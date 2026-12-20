const findUser = (n) => (n === "alice" ? "alice@example.com" : null);
try {
  const email = findUser("bob");
  console.log(email.length);
} catch (e) {
  console.log(`JS     : ${e.constructor.name} at runtime: ${e.message}`);
}
