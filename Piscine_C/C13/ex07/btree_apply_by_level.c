/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   btree_apply_by_level.c                             :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/16 15:02:52 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/16 16:29:18 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_btree.h"

void print_level_node(void *item, int current_level, int is_first_elem)
{
    (void)current_level;
    (void)is_first_elem;
    int value = *(int *)item;
    char c = value + '0';
    write(1, &c, 1);
}

int ft_intcmp(void *a, void *b)
{
    int x = *(int *)a;
    int y = *(int *)b;
    return x - y;
}

t_btree *btree_create_node(void *item)
{
    t_btree *node = malloc(sizeof(t_btree));
    node->item = item;
    node->left = NULL;
    node->right = NULL;
    return node;
}

void *btree_insert_data(t_btree **root, void *item, int (*cmpf)(void *, void *))
{
    if (!*root)
    {
        *root = btree_create_node(item);
        return ;
    }
    if (cmpf((*root)->item, item) < 0)
        btree_insert_data((&(*root)->left), item, cmpf);
    else
        btree_insert_data((&(*root)->right), item, cmpf);
}

int btree_level_count(t_btree *root)
{
    int left;
    int right;

    if(!root)
        return 0;
    left = btree_level_count(root->left);
    right = btree_level_count(root->right);
    if (left > right)
        return 1 + left;
    else
        return 1 + right;
}

void btree_apply_by_level(t_btree *root, void (*applyf)(void *item, int current_level, int is_first_elem))
{
    if (!root)
        return ;
    if (current_level == 0)
    {
        applyf(root, current_level, is_first_elem);
        return ;
    }
    btree_apply_by_level(root->left, applyf, current_level - 1, is_first_elem);
    btree_apply_by_level(root->right, applyf, current_level - 1, 0);
}

int main(void)
{
    int v1 = 2;
    int v2 = 3;
    int v3 = 5;
    int v4 = 1;
    int v5 = 4;

    t_btree *root = NULL;
    btree_insert_data(&root, &v1, ft_intcmp);
    btree_insert_data(&root, &v2, ft_intcmp);
    btree_insert_data(&root, &v3, ft_intcmp);
    btree_insert_data(&root, &v4, ft_intcmp);
    btree_insert_data(&root, &v5, ft_intcmp);
    int o = btree_level_count(&root);
    btree_apply_by_level(&root, void (*applyf)(void *item, o, 1));

    return 0;
}
