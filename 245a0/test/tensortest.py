import tensorflow as tf
a = tf.constant([1, 2, 3, 4])
b = tf.constant([5, 6, 7, 8])
result = tf.add(a, b)
print('Tensor A:', a.numpy())
print('Tensor B:', b.numpy())
print('Addition:', result.numpy())