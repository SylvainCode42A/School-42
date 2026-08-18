/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   btree_insert_data.c                                :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/16 12:41:10 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/16 13:20:31 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_btree.h"

void print_item(void *item)
{
    int value = *(int *)item;
    char c = value + '0';
    write(1, &c, 1);
}

void btree_apply_infix(t_btree *root, void (*applyf)(void *))
{
    if (!root)
        return ;
    btree_apply_infix(root->left, applyf);
    applyf(root->item);
    btree_apply_infix(root->right, applyf);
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

void btree_insert_data(t_btree **root, void *item, int (*cmpf)(void *, void *))
{
    if (!*root)
    {
        *root = btree_create_node(item);
        return ;
    }
    if (cmpf(item, (*root)->item) < 0)
        btree_insert_data(&((*root)->left), item, cmpf);
    else
        btree_insert_data(&((*root)->right), item, cmpf);
}

int main(void)
{
    t_btree *root = NULL;
    int v1 = 4;
    int v2 = 2;
    int v3 = 5;
    int v4 = 1;
    int v5 = 3;

    btree_insert_data(&root, &v1, ft_intcmp);
    btree_insert_data(&root, &v2, ft_intcmp);
    btree_insert_data(&root, &v3, ft_intcmp);
    btree_insert_data(&root, &v4, ft_intcmp);
    btree_insert_data(&root, &v5, ft_intcmp);

    btree_apply_infix(root, print_item);
    write (1, "\n", 1);
    
    return 0;
}
